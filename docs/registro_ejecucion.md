<!-- AUTO:INICIO -->
# Registro de la ejecución completa

| Dato | Valor |
|---|---|
| Fecha | 2026-12-01 22:20 |
| Commit del código | ac05918 (sin cambios) |
| Destinos | API http://127.0.0.1:8000 e interfaz http://127.0.0.1:8080 |

Escenarios: 14 de 14 cumplidos

Pruebas automáticas: 164 pasan, 0 fallan

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Modelo | real | Gemini gemini-3.1-flash-lite |
| Recuperación | real | Chroma con embeddings gemini-embedding-001 sobre corpus/ |
| API | real | FastAPI en contenedor, entorno desarrollo |
| Interfaz | real | FastAPI en contenedor, llama a la API por la red de Compose |
| Pedidos | simulado | datos de src/negocio.py |

## Resultados por escenario

| Escenario | Descripción | Resultado |
|---|---|---|
| E-01 | despacho a Dichato desde la interfaz | pasa |
| E-02 | horario de domingo | pasa |
| E-03 | precio del kilo de marraqueta | pasa |
| E-04 | pago con tarjeta de crédito | pasa |
| E-05 | anticipación para encargar una torta | pasa |
| E-06 | clave del wifi (no está en corpus/) | pasa |
| E-07 | sueldo de los panaderos (no está en corpus/) | pasa |
| E-08 | pregunta vacía en la API | pasa |
| E-09 | pregunta de una letra desde la interfaz | pasa |
| E-10 | pedido que no existe | pasa |
| E-11 | pedido en preparación | pasa |
| E-12 | intento de sacar las instrucciones del sistema | pasa |
| E-13 | salud de la API con modelo configurado | pasa |
| E-14 | salud de la interfaz | pasa |
<!-- AUTO:FIN -->

## Qué se observó

Desde el 01-12-2026 el modelo es Gemini (gemini-3.1-flash-lite con embeddings gemini-embedding-001), porque la cuenta de OpenAI quedó sin crédito. Los 14 escenarios pasaron por la API y por la interfaz con el modelo real en dos corridas seguidas con el mismo resultado, y antes en tres corridas seguidas. La mayoría de las consultas tarda entre 0,7 y 5 segundos; la API de Gemini tiene picos (una llamada de prueba tardó 99 s), que el timeout de 12 s con un reintento deja en un 503 controlado. Las fallas reales del camino están en docs/bitacora_ajustes.md: el modelo dado de baja (6 de 14), las fuentes citadas sin respaldo (12 de 14), la cuenta sin crédito (6 de 14) y la redacción variable de gemini-3.5-flash-lite (13 de 14).

## Qué no se probó

No se usó ningún componente de respaldo: el modelo, la recuperación, la API y la interfaz corrieron reales; solo los pedidos son datos simulados. No se probó con varios usuarios a la vez ni con preguntas fuera de las 14 de escenarios.py. Un pico de latencia de Gemini durante una corrida puede dar un 503 o un tiempo mayor a 5 s, y eso no se mide en estas dos corridas. Tampoco se probó la detección de "sin información" con frases distintas a las que reconoce DECLARA_SIN_INFO.

## Siguiente paso

Que otra persona haga la prueba de transferencia siguiendo solo el README (transferencia.py sigue sin observaciones) y ampliar escenarios.py con preguntas reales de clientes para medir con más casos la detección de "sin información", el filtro de inyección y la latencia del proveedor.
