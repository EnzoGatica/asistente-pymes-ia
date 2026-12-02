"""Ejemplos que ilustran la API. Se ejecutan al generar docs/api.md.

Cada ejemplo es una petición real contra la aplicación en memoria: la respuesta que aparece en la
documentación es la que el servicio devuelve, no una escrita a mano. Para que el documento no cambie
entre corridas, las consultas usan el modelo simulado de dobles.py con el texto de "modelo"; con el
modelo real el texto de "respuesta" varía, pero la forma es la misma.
"""

SIN_CLAVE = {"GEMINI_API_KEY": "", "ENTORNO": "desarrollo"}

EJEMPLOS = [
    {"id": "E-01", "titulo": "El servicio esta listo", "metodo": "GET", "ruta": "/salud",
     "entorno": {"GEMINI_API_KEY": "x", "ENTORNO": "desarrollo"}},
    {"id": "E-02", "titulo": "Una pregunta que corpus/ responde", "metodo": "POST", "ruta": "/consultas",
     "json": {"pregunta": "¿Despachan a Dichato?"},
     "modelo": "Sí, despachamos a Dichato por $3.500 [despacho.md]."},
    {"id": "E-03", "titulo": "Una pregunta que corpus/ no cubre", "metodo": "POST", "ruta": "/consultas",
     "json": {"pregunta": "¿Cuál es la clave del wifi del local?"},
     "modelo": "Lo siento, no tengo información sobre la clave del wifi."},
    {"id": "E-04", "titulo": "Falta el campo pregunta", "metodo": "POST", "ruta": "/consultas",
     "json": {"question": "despacho a Dichato"}},
    {"id": "E-05", "titulo": "Un pedido que existe", "metodo": "GET", "ruta": "/pedidos/P-1001"},
    {"id": "E-06", "titulo": "Un pedido que no existe", "metodo": "GET", "ruta": "/pedidos/P-9999"},
    {"id": "E-07", "titulo": "Un codigo de pedido mal formado", "metodo": "GET", "ruta": "/pedidos/1001"},
    {"id": "E-08", "titulo": "Una consulta sin la clave del modelo", "metodo": "POST", "ruta": "/consultas",
     "json": {"pregunta": "¿Despachan a Dichato?"}, "entorno": SIN_CLAVE},
    {"id": "E-09", "titulo": "La salud sin la clave del modelo", "metodo": "GET", "ruta": "/salud",
     "entorno": SIN_CLAVE},
]

# Qué significa cada campo de la respuesta de /salud.
SALUD_CAMPOS = {
    "estado": "ok si el servicio está arriba.",
    "entorno": "Valor de ENTORNO: desarrollo o produccion.",
    "modelo": "configurado si hay GEMINI_API_KEY; sin clave si no (las consultas responden 503).",
}
