import pytest
import xml.etree.ElementTree as ET
from integrador import cargar_registros, validar_registro, convertir_a_xml


def test_registro_valido():
    fila = {"rfc": "XAXX010101000", "monto_total": "150.50"}
    valido, mensaje = validar_registro(fila)
    assert valido is True
    assert mensaje == "OK"


def test_sin_rfc():
    fila = {"rfc": "   ", "monto_total": "150.50"}
    valido, mensaje = validar_registro(fila)
    assert valido is False
    assert mensaje == "falta RFC del cliente"


def test_monto_negativo_o_cero():
    fila = {"rfc": "XAXX010101000", "monto_total": "-10"}
    valido, mensaje = validar_registro(fila)
    assert valido is False
    assert "monto inválido" in mensaje


def test_monto_no_numerico():
    fila = {"rfc": "XAXX010101000", "monto_total": "abc"}
    valido, mensaje = validar_registro(fila)
    assert valido is False
    assert mensaje == "monto_total no es un número válido"


def test_convertir_a_xml():
    fila = {
        "id_pedido": "101",
        "cliente": "Acme SA",
        "rfc": "ACM010101ABC",
        "monto_total": "500.00",
        "moneda": "MXN",
    }
    xml_bytes = convertir_a_xml(fila)
    root = ET.fromstring(xml_bytes)

    assert root.tag == "Invoice"
    assert root.find("OrderNumber").text == "101"
    assert root.find("Buyer").text == "Acme SA"
    assert root.find("TaxID").text == "ACM010101ABC"
    assert root.find("TotalAmount").text == "500.00"
    assert root.find("Currency").text == "MXN"


def test_cargar_registros_formato_no_soportado():
    with pytest.raises(ValueError, match="Formato no soportado"):
        cargar_registros("archivo.txt")