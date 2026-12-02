"""Registro de la prueba de transferencia con un compañero (Bloque 45).

Una persona que no conoce el proyecto lo pone en marcha usando solo el README y docs/api.md,
mientras quien lo hizo la observa sin ayudarla. Aquí se anota lo que pasó, no lo que se quiso decir.

Pendiente: la prueba todavía no se hace. No hay lector, pasadas ni observaciones, y
verificar_transferencia.py lo dice. Cuando se haga, se completan LECTOR, PASADAS y OBSERVACIONES
con el formato de abajo y se ejecuta python registrar_transferencia.py --escribir.

Formato de una observación: {"id": "T-01", "pasada": 1, "momento": "...", "que_paso": "...",
"pregunto": bool, "causa": una de CAUSAS, "arreglo": "...", "estado": una de ESTADOS};
con causa documentacion o entorno, "verificacion": (archivo, frase); con causa producto, "ref": "LIM-NN".
"""

LECTOR = "pendiente: la prueba con un compañero todavía no se hace"
META = {"minutos": 30, "preguntas": 0}
CAUSAS = ("documentacion", "entorno", "expectativa", "producto")
ESTADOS = ("resuelta", "declarada")

PASADAS = []

OBSERVACIONES = []
