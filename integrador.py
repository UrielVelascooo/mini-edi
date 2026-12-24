import csv
import json
import logging
import os
import requests
import xml.etree.ElementTree as ET

# Configuración de logs: muestra en consola y guarda en archivo con fecha y hora
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("reporte_integracion.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# Usa variable de entorno (clave para Docker) o localhost por defecto
URL_EMPRESA_B = os.getenv("URL_EMPRESA_B", "http://127.0.0.1:5001/api/recibir-factura")

def cargar_registros(ruta_archivo):
    extension = os.path.splitext(ruta_archivo)[1].lower()
    if extension == ".csv":
        with open(ruta_archivo, mode="r", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    elif extension == ".json":
        with open(ruta_archivo, mode="r", encoding="utf-8") as f:
            return json.load(f)
    else:
        raise ValueError(f"Formato no soportado: {extension}")

def validar_registro(fila):
    rfc = str(fila.get("rfc", "")).strip()
    if not rfc:
        return False, "falta RFC del cliente"

    try:
        monto = float(fila.get("monto_total", 0))
        if monto <= 0:
            return False, f"monto inválido ({monto})"
    except ValueError:
        return False, "monto_total no es un número válido"

    return True, "OK"

def convertir_a_xml(fila):
    invoice = ET.Element("Invoice")
    ET.SubElement(invoice, "OrderNumber").text = str(fila["id_pedido"])
    ET.SubElement(invoice, "Buyer").text = str(fila["cliente"])
    ET.SubElement(invoice, "TaxID").text = str(fila["rfc"])
    ET.SubElement(invoice, "TotalAmount").text = str(fila["monto_total"])
    ET.SubElement(invoice, "Currency").text = str(fila["moneda"])
    return ET.tostring(invoice, encoding="utf-8", xml_declaration=True)

def procesar_archivo(ruta_archivo):
    logging.info(f"--- Procesando archivo: {ruta_archivo} ---")
    registros = cargar_registros(ruta_archivo)

    for fila in registros:
        pedido = fila.get("id_pedido", "DESCONOCIDO")

        es_valido, motivo = validar_registro(fila)
        if not es_valido:
            logging.warning(f"Pedido {pedido} | ESTADO: OMITIDO | Motivo: {motivo}")
            continue

        xml_bytes = convertir_a_xml(fila)

        try:
            respuesta = requests.post(
                URL_EMPRESA_B,
                data=xml_bytes,
                headers={"Content-Type": "application/xml"},
                timeout=5
            )
            if respuesta.status_code == 200:
                logging.info(f"Pedido {pedido} | ESTADO: ENTREGADO")
            else:
                logging.error(f"Pedido {pedido} | ESTADO: RECHAZADO | Detalle: {respuesta.text}")
        except requests.exceptions.RequestException as e:
            logging.error(f"Pedido {pedido} | ESTADO: ERROR_CONEXION | Detalle: {e}")

if __name__ == "__main__":
    procesar_archivo("facturas.csv")
    procesar_archivo("facturas.json")