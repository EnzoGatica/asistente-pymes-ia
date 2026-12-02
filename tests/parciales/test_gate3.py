from pathlib import Path

import rubrica_gate3 as r
import verificar_gate3 as g


def perfectos():
    return {f: (5, 5) for f in g.FUENTES}


def test_los_pesos_suman_100():
    assert sum(c["peso"] for c in r.CRITERIOS) == 100


def test_cada_fuente_de_la_rubrica_tiene_comando_y_cada_comando_se_usa():
    en_rubrica = {f for c in r.CRITERIOS for f in c["fuentes"]}
    en_rubrica |= {f for nc in r.NO_COMPENSABLES for f in nc["fuentes"]}
    assert en_rubrica == set(g.FUENTES)


def test_cada_comando_apunta_a_un_archivo_que_existe():
    for orden, _ in g.FUENTES.values():
        scripts = [a for a in orden if a.endswith(".py")]
        assert all(Path(s).is_file() for s in scripts), orden


def test_una_fuente_a_medias_resta_solo_su_parte():
    resultados = perfectos()
    resultados["readme"] = (4, 8)
    por_id = {c["id"]: p for c, p, _ in g.puntuar(resultados)}
    assert por_id["C7"] == 5 * (0.5 + 1) / 2
    assert por_id["C1"] == 10


def test_un_criterio_sin_evidencia_vale_cero():
    resultados = {f: v for f, v in perfectos().items()
                  if f not in ("readme", "transferencia")}
    por_id = {c["id"]: p for c, p, _ in g.puntuar(resultados)}
    assert por_id["C7"] == 0


def test_un_secreto_expuesto_no_se_compensa_con_el_resto():
    resultados = perfectos()
    resultados["secretos"] = (4, 5)
    fallan = g.no_compensables_que_fallan(resultados)
    assert [nc["id"] for nc, _ in fallan] == ["NC-4"]
    assert g.decidir(95.0, fallan, [])[0] == "NO APRUEBA"


def test_sin_evidencia_de_un_no_compensable_tambien_falla():
    resultados = perfectos()
    del resultados["secretos"]
    fallan = g.no_compensables_que_fallan(resultados)
    assert "sin evidencia" in fallan[0][1]
    # lo que solo confirma el evaluador no lo decide ningun programa
    assert "NC-3" not in [nc["id"] for nc, _ in fallan]
    assert [i for i, _ in g.confirma_el_evaluador()] == ["NC-3", "NC-4"]


def test_contrato_la_nota_es_4_en_el_umbral_y_7_con_100():
    assert g.nota(r.UMBRAL) == 4.0
    assert g.nota(100) == 7.0
    assert g.nota(0) == 1.0
