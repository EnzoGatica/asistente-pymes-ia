"""Componente: DECLARA_SIN_INFO (texto del modelo -> ¿declara que el contexto no alcanza?)."""
from servicio_rag import DECLARA_SIN_INFO


def test_reconoce_no_contamos_con_informacion():
    assert DECLARA_SIN_INFO.search("Lo siento, no contamos con información sobre el wifi.")


def test_reconoce_no_tengo_informacion_sin_tilde_y_en_mayusculas():
    assert DECLARA_SIN_INFO.search("NO TENGO INFORMACION de eso.")


def test_una_respuesta_con_datos_no_se_marca():
    assert not DECLARA_SIN_INFO.search("Sí, despachamos a Dichato por $3.500 [despacho.md].")


def test_contrato_solo_marca_frases_de_falta_de_informacion():
    marcadas = [
        t for t in (
            "No dispongo de información sobre eso.",
            "No tenemos la información del sueldo.",
            "Tenemos información de despacho: $3.500.",
            "No despachamos a Penco.",
        ) if DECLARA_SIN_INFO.search(t)
    ]
    assert marcadas == ["No dispongo de información sobre eso.", "No tenemos la información del sueldo."]


def test_reconoce_las_frases_de_gemini_sobre_el_contexto():
    for texto in (
        "El contexto no entrega información sobre cuánto gana un panadero.",
        "El contexto no contiene información sobre el wifi.",
        "No hay información sobre eso en los documentos.",
    ):
        assert DECLARA_SIN_INFO.search(texto), texto
