# Bitácora de ajustes

Ejecución de extremo a extremo con `escenarios.py` (14 escenarios en 6 categorías) y `ejecutar_escenarios.py`, contra la API y la interfaz. Las cifras "Antes" se midieron el 25-11-2026 volviendo temporalmente al código previo a cada cambio, con los mismos 14 escenarios; "Después" es la corrida con el cambio aplicado.

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-01 a E-07 y E-12: toda consulta al modelo respondía 503 (OpenAI devuelve 404 "gpt-4.1-nano has been deprecated") | configuración | MODELO pasa de gpt-4.1-nano a gpt-4.1-mini, el respaldo previsto en docs/decision-arquitectura.md | 6 de 14 | 12 de 14 | conservar |
| 2 | E-06 y E-07: el modelo decía "no contamos con información" pero la respuesta citaba horarios.md y sobre_nosotros.md | componente | servicio_rag.py reconoce cuando el modelo declara que no tiene la información y responde el mensaje estándar con fuentes vacías (prueba parcial tests/parciales/test_sin_cobertura.py) | 12 de 14 | 14 de 14 | conservar |
| 3 | E-01 a E-07 y E-12 respondían 503: la cuenta de OpenAI quedó sin crédito (429 credit_balance_exhausted) | configuración | Proveedor Gemini en src/proveedor.py: gemini-3.5-flash-lite y gemini-embedding-001, índice rehecho con los embeddings nuevos | 6 de 14 | 13 de 14 | conservar |
| 4 | E-07: gemini-3.5-flash-lite dijo "El contexto no entrega información" y el servicio le pegó tres fuentes | componente | DECLARA_SIN_INFO reconoce también "no entrega / contiene / incluye / menciona / hay información" (prueba parcial que falló primero) | 13 de 14 | 13 de 14 | conservar |
| 5 | Resultados distintos entre corridas (14, 13 y 13 de 14) y llamadas que pasaban de 30 s: flash-lite 3.5 no acepta temperature y la API tiene picos (una llamada tardó 99 s) | configuración | gemini-3.1-flash-lite con temperature=0, timeout de 12 s y un reintento | 13 de 14 | 14 de 14 | conservar |

Las iteraciones 3 a 5 son del 01-12-2026: la "Antes" de la 3 se midió con el código de main (OpenAI) y la "Después" de la 5 se repitió tres veces seguidas con 14 de 14. Cada cambio se probó primero con una prueba que fallaba (tests/test_gate2.py::test_6 para la iteración 2) y después con los 14 escenarios completos.
