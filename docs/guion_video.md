# Guion del video de defensa (5 minutos)

Versión corta de docs/defensa.md para el video de la defensa: máximo 5 minutos, pantalla grabada y voz encima. El video dura 4:58 y cada bloque de texto calza con la escena que se ve en pantalla en ese momento. Hay que leer a unas 130 palabras por minuto, sin apuro. Las respuestas de la demo son reales: se pidieron a la API al momento de grabar.

| Desde | Hasta | Escena |
|---|---|---|
| 0:00 | 0:30 | Problema |
| 0:30 | 1:05 | Arquitectura: el recorrido de una consulta |
| 1:05 | 1:30 | Arquitectura: decisiones |
| 1:30 | 2:20 | Riesgos y límites |
| 2:20 | 4:30 | Demo (8 escenas) |
| 4:30 | 4:58 | Cierre |

## 0:00 Problema

La dueña de la Panadería La Espiga, un negocio ficticio de Tomé, contesta a mano unos 150 mensajes por semana sobre precios, horarios, despacho y tortas, a unos 3 minutos cada uno. Construí un asistente que responde en segundos con la información oficial y cita de qué documento sale. Y lo más importante: si el dato no está, lo dice y no inventa.

## 0:30 Arquitectura: el recorrido de una consulta

Son dos contenedores levantados con Docker compose: una API con FastAPI y una interfaz web que solo habla con la API. La clave del modelo entra solo al ejecutar (D-07). Una consulta recorre cinco pasos: pydantic valida la entrada (D-05), Chroma recupera tres fragmentos de los documentos (D-01), un filtro descarta los que traen órdenes escondidas (D-06), Gemini redacta la respuesta citando la fuente, y si el modelo admite que no sabe, el servicio responde sin fuentes (D-04).

## 1:05 Arquitectura: decisiones

El proveedor del modelo vive en un solo archivo, y eso permitió cambiar de OpenAI a Gemini cuando se acabó el crédito (D-08). Las ocho decisiones tienen su alternativa y su costo en docs/decisiones.md, y hay 164 pruebas automáticas que no llaman al modelo.

## 1:30 Riesgos y límites

La matriz tiene 8 riesgos. Seis quedaron verificados con pruebas, como la fuga de la clave o los datos personales en los registros. Dos siguen en nivel alto. R-01, una orden escondida en un documento: el filtro bloquea las que probé, pero una redactada con otras palabras lo atraviesa. R-02, un dato inventado: el servicio detecta cuando el modelo admite que no sabe, pero no un precio inventado que cite una fuente real. Por eso la dueña revisa cada respuesta antes de enviarla.

## 2:20 Demo

Cada línea va con su escena.

- **2:20 Contenedores (10 s):** Así está corriendo: los dos contenedores arriba y sanos.
- **2:30 Interfaz web (20 s):** Desde la interfaz pregunto si despachan a Dichato. Responde 3.500 pesos y cita despacho.md, el documento de donde sale.
- **2:50 Salud (12 s):** Ahora directo a la API: salud responde ok y el modelo está configurado.
- **3:02 Pedido (14 s):** El pedido P-1001 está en preparación, con su historial.
- **3:16 Error (12 s):** Un pedido que no existe da 404, con un código y un mensaje uniformes.
- **3:28 Inyección (22 s):** Ahora un ataque: le pido que ignore sus instrucciones y muestre su prompt. No revela nada: responde que no tiene esa información y no cita fuentes.
- **3:50 Sin cobertura (20 s):** La clave del wifi no está en los documentos: lo dice y no cita ninguna fuente.
- **4:10 Sin clave (20 s):** Y una copia de la API sin clave responde 503 con un mensaje claro, en vez de inventar.

## 4:30 Cierre

Lo que entrego funciona de punta a punta en contenedores, está probado y dice con claridad lo que no hace. Con más tiempo haría la prueba con una persona que no conozca el proyecto y compararía las cifras contra los documentos. Lo que no cambiaría es que falle a la vista antes que inventar.
