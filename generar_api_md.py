"""Genera docs/api.md ejecutando cada ejemplo contra la aplicacion.

Uso:
    python generar_api_md.py              # escribe docs/api.md
    python generar_api_md.py --comprobar  # falla si no esta al dia
Se ejecuta desde la raiz del repositorio. No llama a OpenAI: las consultas usan el modelo simulado.
"""

import contextlib
import json
import os
import re
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from dobles import motor_simulado
from ejemplos_api import EJEMPLOS, SALUD_CAMPOS
from negocio import PEDIDOS
from servicio import logica
from servicio.main import app

SALIDA = Path("docs/api.md")
BASE = "http://127.0.0.1:8000"
CORRECTA = "Respuesta correcta."
TRACE = re.compile(r"trace-[0-9a-f]{8}")


def regla(esquema):
    """Resume las restricciones de un campo en una frase corta."""
    partes = []
    if "minLength" in esquema and "maxLength" in esquema:
        minimo, maximo = esquema["minLength"], esquema["maxLength"]
        partes.append(f"{minimo} a {maximo} caracteres")
    if "pattern" in esquema:
        partes.append(f"formato `{esquema['pattern']}`")
    return ", ".join(partes) or "sin restriccion"


def esquema_de(spec, ref):
    return spec["components"]["schemas"][ref.rsplit("/", 1)[1]]


def curl(ej):
    orden = f"curl -s {BASE}{ej['ruta']}"
    if "json" in ej:
        cuerpo = json.dumps(ej["json"], ensure_ascii=False)
        orden = (
            f"curl -s -X {ej['metodo']} {BASE}{ej['ruta']} \\\n"
            '  -H "Content-Type: application/json" \\\n'
            f"  -d '{cuerpo}'"
        )
    return orden


def python_de(ej):
    """El mismo ejemplo como una linea de Python (PowerShell no acepta el curl con JSON)."""
    url = f"{BASE}{ej['ruta']}"
    if "json" in ej:
        llamada = f"httpx2.post('{url}', json={ej['json']!r})"
    else:
        llamada = f"httpx2.get('{url}')"
    return f'python -c "import httpx2; r = {llamada}; print(r.status_code, r.json())"'


@contextlib.contextmanager
def con_entorno(entorno):
    """Fija variables de entorno y las restaura al salir."""
    antes = {n: os.environ.get(n) for n in entorno}
    os.environ.update(entorno)
    try:
        yield
    finally:
        for nombre, valor in antes.items():
            if valor is None:
                os.environ.pop(nombre, None)
            else:
                os.environ[nombre] = valor


def condicion(ej):
    """Frase que dice con que variables se obtiene el ejemplo (sin mostrar valores de secretos)."""
    partes = []
    for nombre, valor in ej.get("entorno", {}).items():
        if not valor:
            partes.append(f"sin `{nombre}`")
        elif "KEY" in nombre:
            partes.append(f"con `{nombre}` definida")
        else:
            partes.append(f"con `{nombre}={valor}`")
    return f"Se obtiene arrancando el servicio {' y '.join(partes)}." if partes else None


def ejecutar(cliente, ej):
    with con_entorno(ej.get("entorno", {})):
        if "modelo" in ej:
            with motor_simulado(ej["modelo"]):
                r = cliente.request(ej["metodo"], ej["ruta"], json=ej.get("json"))
        else:
            r = cliente.request(ej["metodo"], ej["ruta"], json=ej.get("json"))
    return r.status_code, r.json()


def ruta_de(ejemplo_ruta):
    """/pedidos/P-1001 se documenta bajo /pedidos/{codigo}."""
    if ejemplo_ruta.startswith("/pedidos/"):
        return "/pedidos/{codigo}"
    return ejemplo_ruta


def seccion_ejemplo(cliente, ej):
    estado, cuerpo = ejecutar(cliente, ej)
    texto = TRACE.sub("trace-xxxxxxxx", json.dumps(cuerpo, ensure_ascii=False, indent=2))
    lineas = [f"#### {ej['id']}. {ej['titulo']}", ""]
    if condicion(ej):
        lineas += [condicion(ej), ""]
    if "modelo" in ej:
        lineas += ["Con el modelo simulado; con el modelo real el texto de la respuesta varía.", ""]
    return lineas + [
        "```", curl(ej), "```", "",
        "En Windows PowerShell, o si prefieres Python:", "",
        "```", python_de(ej), "```", "",
        f"Respuesta: estado **{estado}**.", "",
        "```json", texto, "```", "",
    ]


def datos_extra(ruta):
    """Tablas que el contrato no tiene y quien usa la API necesita."""
    if ruta == "/salud":
        lineas = ["**Campos de la respuesta**", "", "| Campo | Significado |", "|-------|-------------|"]
        lineas += [f"| `{nombre}` | {texto} |" for nombre, texto in SALUD_CAMPOS.items()]
        return lineas + [""]
    if ruta.startswith("/pedidos/"):
        lineas = ["**Pedidos que existen (datos simulados)**", "", "| Pedido | Estado |", "|--------|--------|"]
        lineas += [f"| `{codigo}` | {datos['estado']} |" for codigo, datos in PEDIDOS.items()]
        return lineas + ["", "Cualquier otro pedido da 404.", ""]
    return []


def seccion_operacion(cliente, spec, metodo, ruta, op):
    lineas = [f"## {metodo.upper()} {ruta}", "", op["summary"] + ".", ""]
    if op.get("description"):
        lineas += [op["description"], ""]
    for p in op.get("parameters", []):
        lineas += [
            "**Parametro de ruta**", "",
            "| Nombre | Regla | Descripcion |",
            "|--------|-------|-------------|",
            f"| `{p['name']}` | {regla(p['schema'])} | {p['description']} |", "",
        ]
    if "requestBody" in op:
        ref = op["requestBody"]["content"]["application/json"]
        campos = esquema_de(spec, ref["schema"]["$ref"])["properties"]
        lineas += ["**Cuerpo (JSON)**", "", "| Campo | Regla | Descripcion |", "|-------|-------|-------------|"]
        for nombre, e in campos.items():
            lineas.append(f"| `{nombre}` | {regla(e)} | {e['description']} |")
        lineas.append("")
    lineas += ["**Respuestas**", "", "| Estado | Significado |", "|--------|-------------|"]
    for codigo, r in op["responses"].items():
        texto = CORRECTA if codigo == "200" else r["description"]
        lineas.append(f"| {codigo} | {texto} |")
    lineas += [""] + datos_extra(ruta) + ["**Ejemplos**", ""]
    for ej in EJEMPLOS:
        if ej["metodo"] == metodo.upper() and ruta_de(ej["ruta"]) == ruta:
            lineas += seccion_ejemplo(cliente, ej)
    return lineas


def seccion_errores(spec):
    campos = esquema_de(spec, "#/components/schemas/Error")
    lineas = [
        "## Formato de los errores", "",
        "Todos los errores (404, 405, 422, 500 y 503) tienen la misma forma:", "",
        "| Campo | Descripcion |", "|-------|-------------|",
    ]
    for nombre, e in campos["properties"].items():
        lineas.append(f"| `{nombre}` | {e['description']} |")
    return lineas + [""]


def sin_ejemplos(spec):
    """Operaciones del servicio que ningun ejemplo ilustra."""
    cubiertas = {(ej["metodo"], ruta_de(ej["ruta"])) for ej in EJEMPLOS}
    return [
        f"{metodo.upper()} {ruta}"
        for ruta, metodos in spec["paths"].items()
        for metodo in metodos
        if (metodo.upper(), ruta) not in cubiertas
    ]


def documento():
    cliente = TestClient(app, raise_server_exceptions=False)
    spec = app.openapi()
    lineas = [
        "# Referencia de la API", "",
        "Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.", "",
        f"Direccion base: {BASE}", "",
    ]
    for ruta, metodos in spec["paths"].items():
        for metodo, op in metodos.items():
            lineas += seccion_operacion(cliente, spec, metodo, ruta, op)
    lineas += seccion_errores(spec)
    logica._motor = None  # el documento no deja un motor armado en el proceso
    return "\n".join(lineas)


def main(argumentos):
    faltan = sin_ejemplos(app.openapi())
    if faltan:
        print("sin ejemplos: " + ", ".join(faltan))
        return 1
    texto = documento()
    if "--comprobar" in argumentos:
        actual = SALIDA.read_text(encoding="utf-8") if SALIDA.exists() else ""
        if actual != texto:
            print(f"{SALIDA} esta desactualizado: ejecuta python generar_api_md.py")
            return 1
        print(f"{SALIDA} esta al dia con el servicio")
        return 0
    SALIDA.write_text(texto, encoding="utf-8", newline="\n")
    print(f"escrito {SALIDA}: {len(EJEMPLOS)} ejemplos ejecutados")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
