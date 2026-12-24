from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route("/api/recibir-factura", methods=["POST"])
def recibir_factura():
    xml_data = request.data.decode("utf-8")
    try:
        # Valida que el texto recibido sea un XML bien formado
        root = ET.fromstring(xml_data)
        order_id = root.find("OrderNumber").text
        total = root.find("TotalAmount").text
        print(f"[EMPRESA B] ✅ Factura recibida -> Pedido: {order_id} | Total: {total}")
        return {"status": "Aceptado", "order": order_id}, 200
    except Exception as e:
        print(f"[EMPRESA B] ❌ XML inválido: {e}")
        return {"status": "Rechazado", "error": str(e)}, 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)