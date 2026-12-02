import registrar_transferencia as reg
import transferencia as t
import verificar_transferencia as v

OBSERVACION = {"id": "T-01", "pasada": 1, "momento": "usar la API", "que_paso": "x", "pregunto": True,
               "causa": "producto", "arreglo": "x", "ref": "LIM-01", "estado": "declarada"}


def test_la_meta_exige_tiempo_y_cero_preguntas():
    buena = {"llego_a_respuesta": True, "minutos": 30, "preguntas_al_autor": 0}
    assert reg.cumple(buena)
    assert not reg.cumple({**buena, "minutos": 31})
    assert not reg.cumple({**buena, "preguntas_al_autor": 1})
    assert not reg.cumple({**buena, "llego_a_respuesta": False})


def test_sin_prueba_hecha_no_pasa_en_vacio():
    ok, evidencia = v.estructura()
    assert not ok and "no hay observaciones" in evidencia
    ok, evidencia = v.meta_cumplida()
    assert not ok and "pendiente" in evidencia


def test_una_pregunta_de_mas_se_detecta(monkeypatch):
    monkeypatch.setattr(t, "PASADAS", [{"numero": 1, "minutos": 20, "preguntas_al_autor": 2,
                                        "llego_a_respuesta": True}])
    monkeypatch.setattr(t, "OBSERVACIONES", [OBSERVACION])
    ok, evidencia = v.preguntas_coherentes()
    assert not ok and "pasada 1" in evidencia


def test_un_producto_sin_limitacion_no_pasa(monkeypatch):
    monkeypatch.setattr(t, "OBSERVACIONES", [dict(OBSERVACION, ref="pendiente")])
    ok, evidencia = v.productos_declarados()
    assert not ok and "T-01" in evidencia


def test_contrato_la_huella_cambia_si_cambia_una_observacion(monkeypatch):
    antes = reg.huella()
    monkeypatch.setattr(t, "OBSERVACIONES", [OBSERVACION])
    assert reg.huella() != antes
