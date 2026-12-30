from receptor_b import app


def test_recibir_factura_valida():
    client = app.test_client()
    xml_valido = """<?xml version='1.0' encoding='utf-8'?>
    <Invoice>
        <OrderNumber>101</OrderNumber>
        <TotalAmount>500.00</TotalAmount>
    </Invoice>"""

    respuesta = client.post(
        "/api/recibir-factura",
        data=xml_valido,
        content_type="application/xml",
    )

    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"status": "Aceptado", "order": "101"}


def test_recibir_factura_xml_invalido():
    client = app.test_client()

    respuesta = client.post(
        "/api/recibir-factura",
        data="<Invoice><OrderNumber>sin cerrar",
        content_type="application/xml",
    )

    assert respuesta.status_code == 400
    assert respuesta.get_json()["status"] == "Rechazado"


def test_recibir_factura_faltan_etiquetas():
    client = app.test_client()

    respuesta = client.post(
        "/api/recibir-factura",
        data="<Invoice><Buyer>Acme</Buyer></Invoice>",
        content_type="application/xml",
    )

    assert respuesta.status_code == 400
    assert respuesta.get_json()["status"] == "Rechazado"