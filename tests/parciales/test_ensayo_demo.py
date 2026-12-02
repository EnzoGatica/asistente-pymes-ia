import ensayo_demo as e

PASO = {"id": "PASO-X", "estado": 200, "contiene": ["despacho.md"], "no_contiene": ["<contexto>"]}


def test_un_paso_con_la_respuesta_esperada_pasa():
    ok, _ = e.evaluar(PASO, 200, '{"fuentes":["despacho.md"]}', 1.0)
    assert ok


def test_un_estado_distinto_falla():
    ok, evidencia = e.evaluar(PASO, 503, '{"fuentes":["despacho.md"]}', 1.0)
    assert not ok and "503" in evidencia


def test_un_texto_ausente_o_prohibido_falla():
    assert not e.evaluar(PASO, 200, "{}", 1.0)[0]
    assert not e.evaluar(PASO, 200, "despacho.md <contexto>", 1.0)[0]


def test_una_respuesta_lenta_falla():
    ok, evidencia = e.evaluar(PASO, 200, "despacho.md", e.TOPE_DE_RESPUESTA + 1)
    assert not ok and "tope" in evidencia


def test_si_el_servicio_no_arranca_ningun_paso_pasa_en_vacio():
    resultados, _, _ = e.ensayar({"con_modelo": None, "sin_modelo": None})
    assert len(resultados) == len(e.PASOS)
    assert not any(ok for _, _, ok, _ in resultados)


def test_hablar_mas_de_la_cuenta_no_cabe():
    ok, _ = e.tiempo(habla=70, servicio=0.0)
    assert not ok
    ok, _ = e.tiempo(habla=40, servicio=0.0)
    assert ok


def test_contrato_la_huella_ignora_el_texto_del_modelo_y_no_el_estado():
    base = [[200, "texto A " + " ".join(p["contiene"])] for p in e.PASOS]
    otro_texto = [[200, "texto B " + " ".join(p["contiene"])] for p in e.PASOS]
    otro_estado = [[500, t] for _, t in base]
    assert e.huella(base) == e.huella(otro_texto)
    assert e.huella(base) != e.huella(otro_estado)
