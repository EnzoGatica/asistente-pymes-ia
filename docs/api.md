# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |

**Campos de la respuesta**

| Campo | Significado |
|-------|-------------|
| `estado` | ok si el servicio está arriba. |
| `entorno` | Valor de ENTORNO: desarrollo o produccion. |
| `modelo` | configurado si hay GEMINI_API_KEY; sin clave si no (las consultas responden 503). |

**Ejemplos**

#### E-01. El servicio esta listo

Se obtiene arrancando el servicio con `GEMINI_API_KEY` definida y con `ENTORNO=desarrollo`.

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "entorno": "desarrollo",
  "modelo": "configurado"
}
```

#### E-09. La salud sin la clave del modelo

Se obtiene arrancando el servicio sin `GEMINI_API_KEY` y con `ENTORNO=desarrollo`.

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

## POST /consultas

Consultar la información del negocio.

Devuelve la respuesta, los documentos que la respaldan y el trace_id de la consulta.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `pregunta` | 3 a 500 caracteres | Pregunta del cliente, en lenguaje natural (3 a 500 caracteres). |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | La entrada no cumple el esquema. |
| 503 | El proveedor del modelo no responde. |

**Ejemplos**

#### E-02. Una pregunta que corpus/ responde

Con el modelo simulado; con el modelo real el texto de la respuesta varía.

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "¿Despachan a Dichato?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': '¿Despachan a Dichato?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "Sí, despachamos a Dichato por $3.500 [despacho.md].",
  "fuentes": [
    "despacho.md",
    "ingredientes_alergenos.md",
    "sobre_nosotros.md"
  ],
  "trace_id": "trace-xxxxxxxx"
}
```

#### E-03. Una pregunta que corpus/ no cubre

Con el modelo simulado; con el modelo real el texto de la respuesta varía.

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "¿Cuál es la clave del wifi del local?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': '¿Cuál es la clave del wifi del local?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No tengo información suficiente y verificada para responder esto; te contactará alguien del equipo.",
  "fuentes": [],
  "trace_id": "trace-xxxxxxxx"
}
```

#### E-04. Falta el campo pregunta

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "despacho a Dichato"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'question': 'despacho a Dichato'}); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "pregunta: Field required"
}
```

#### E-08. Una consulta sin la clave del modelo

Se obtiene arrancando el servicio sin `GEMINI_API_KEY` y con `ENTORNO=desarrollo`.

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "¿Despachan a Dichato?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': '¿Despachan a Dichato?'}); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "codigo": "servicio_no_disponible",
  "mensaje": "No pudimos procesar tu mensaje en este momento. Intenta de nuevo en unos minutos."
}
```

## GET /pedidos/{codigo}

Consultar el estado de un pedido.

Devuelve el estado del pedido según los datos simulados.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|--------|-------|-------------|
| `codigo` | formato `^P-\d{4}$` | Código como P-1001. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | La entrada no cumple el esquema. |
| 404 | El pedido no existe. |

**Pedidos que existen (datos simulados)**

| Pedido | Estado |
|--------|--------|
| `P-1001` | en preparación |
| `P-1002` | entregado |

Cualquier otro pedido da 404.

**Ejemplos**

#### E-05. Un pedido que existe

```
curl -s http://127.0.0.1:8000/pedidos/P-1001
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/pedidos/P-1001'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "codigo": "P-1001",
  "estado": "en preparación",
  "total": 6800,
  "historial": [
    "recibido 21-10 18:05",
    "pagado por transferencia 21-10 18:20",
    "en preparación 22-10 07:30"
  ]
}
```

#### E-06. Un pedido que no existe

```
curl -s http://127.0.0.1:8000/pedidos/P-9999
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/pedidos/P-9999'); print(r.status_code, r.json())"
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "El pedido P-9999 no existe."
}
```

#### E-07. Un codigo de pedido mal formado

```
curl -s http://127.0.0.1:8000/pedidos/1001
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/pedidos/1001'); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "codigo: String should match pattern '^P-\\d{4}$'"
}
```

## Formato de los errores

Todos los errores (404, 405, 422, 500 y 503) tienen la misma forma:

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Código corto del error, por ejemplo no_encontrado. |
| `mensaje` | Explicación del error, sin detalles internos. |
