import generar_api_md as g


def test_curl_de_un_get():
    ej = {"metodo": "GET", "ruta": "/salud"}
    assert g.curl(ej) == "curl -s http://127.0.0.1:8000/salud"


def test_curl_de_un_post_lleva_cabecera_y_cuerpo():
    ej = {"metodo": "POST", "ruta": "/consultas", "json": {"a": "é"}}
    orden = g.curl(ej)
    assert "Content-Type: application/json" in orden
    assert "'{\"a\": \"é\"}'" in orden


def test_regla_resume_longitud_y_formato():
    assert g.regla({"minLength": 3, "maxLength": 500}) == "3 a 500 caracteres"
    assert "P-" in g.regla({"pattern": "^P-\\d{4}$"})
    assert g.regla({}) == "sin restriccion"


def test_los_pedidos_se_documentan_bajo_su_plantilla():
    assert g.ruta_de("/pedidos/P-1001") == "/pedidos/{codigo}"
    assert g.ruta_de("/salud") == "/salud"


def test_comprobar_detecta_un_documento_viejo(tmp_path, monkeypatch):
    viejo = tmp_path / "api.md"
    viejo.write_text("# otra cosa", encoding="utf-8")
    monkeypatch.setattr(g, "SALIDA", viejo)
    assert g.main(["--comprobar"]) == 1


def test_comprobar_acepta_el_documento_nuevo(tmp_path, monkeypatch):
    monkeypatch.setattr(g, "SALIDA", tmp_path / "api.md")
    assert g.main([]) == 0
    assert g.main(["--comprobar"]) == 0


def test_todas_las_operaciones_tienen_ejemplos():
    assert g.sin_ejemplos(g.app.openapi()) == []


def test_contrato_la_condicion_no_muestra_el_valor_de_una_clave():
    frase = g.condicion({"entorno": {"OPENAI_API_KEY": "clave-de-prueba-123", "ENTORNO": "desarrollo"}})
    assert "clave-de-prueba-123" not in frase
    assert "`ENTORNO=desarrollo`" in frase
