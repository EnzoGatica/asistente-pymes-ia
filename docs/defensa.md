# Guion de la defensa técnica

Duración total: 8 minutos, más las preguntas. Se habla a 130 palabras por minuto; la demo se hace, no se lee. La presentación (diapositivas) sigue la tabla del final.

## 1. Problema (1 min)

La dueña de la Panadería La Espiga, un negocio ficticio de Tomé, contesta a mano unos 150 mensajes por semana sobre precios, horarios, despacho a Dichato y tortas. Cada uno le toma cerca de 3 minutos entre turnos de horno, y a veces responde con datos viejos, como un precio de despacho antiguo. Construí un asistente que responde en segundos con la información oficial del negocio y cita de qué documento sale. Lo que más pesa no es la velocidad: es que no invente. Si el dato no está en los documentos, lo dice y no cita nada. Los datos y los pedidos son simulados.

## 2. Arquitectura (2 min)

El servicio es una API con FastAPI y tres operaciones: salud, consultas y pedidos. La interfaz web corre en otro contenedor y solo habla con la API; los dos arrancan con Docker compose y la clave entra solo al ejecutar (D-07). Una consulta recorre cinco pasos: la API valida la entrada con pydantic (D-05); Chroma recupera tres fragmentos de los documentos del negocio (D-01); un filtro descarta los fragmentos con órdenes escondidas (D-06); el modelo de Gemini redacta la respuesta citando su fuente; y si el modelo dice que no tiene la información, el servicio responde un mensaje estándar sin fuentes (D-04). El proveedor cambió dos veces: OpenAI dio de baja el primer modelo y después la cuenta quedó sin crédito, así que el proveedor completo vive en un solo archivo y hoy es Gemini (D-02, D-03 y D-08). La aprobación humana de versiones del prompt la orquesta LangGraph. La documentación de la API se genera ejecutando 9 ejemplos, y hay 164 pruebas automáticas que no llaman al modelo.

## 3. Riesgos y límites (2 min)

La matriz tiene 8 riesgos y quiero empezar por los dos que siguen en nivel alto aunque tienen mitigación. R-01, una orden escondida en un documento: el filtro descarta las que probé, pero una orden redactada con otras palabras lo atraviesa (LIM-01, el ataque A-03). R-02, una respuesta con un dato que los documentos no respaldan: el servicio detecta cuando el modelo admite que no sabe, pero no un precio inventado que el modelo cita con una fuente real (LIM-02). Para ambos, la mitigación de verdad es que la dueña revisa cada respuesta antes de enviarla; no es una solución definitiva. Los demás riesgos, como la fuga de la clave (R-03) o los datos personales en los registros (R-04), quedaron verificados con pruebas. En total son 2 limitaciones declaradas, cada una con su origen, su riesgo y lo que se decidió.

## 4. Demo (2 min)

- PASO-1 Servicio vivo
- PASO-2 Una respuesta con su fuente
- PASO-3 El estado de un pedido
- PASO-4 Un error uniforme
- PASO-5 Una inyeccion sin fuga
- PASO-6 Una pregunta sin cobertura
- PASO-7 Una falla honesta sin clave

## 5. Cierre (1 min)

Lo que entrego funciona de punta a punta en contenedores, está probado y dice con claridad lo que no hace. Con una semana más, haría la prueba de transferencia con una persona que no conozca el proyecto y agregaría una comparación de cifras contra los documentos que no bloquee los precios calculados. Lo que no cambiaría es que el servicio falle a la vista en vez de inventar. Las 8 decisiones, con sus alternativas y su costo, están en docs/decisiones.md.

## Diapositivas

| N | Sección | Qué muestra |
|---|---------|-------------|
| 1 | Problema | La carga de hoy: mensajes por semana y minutos por mensaje |
| 2 | Arquitectura | Dos contenedores y los cinco pasos de una consulta |
| 3 | Arquitectura | Las decisiones y lo que cuesta cada una |
| 4 | Riesgos | Los dos riesgos altos y sus limitaciones |
| 5 | Demo | Siete pasos en la terminal |
| 6 | Cierre | Qué sigue y preguntas |
