# Mini-EDI: Integración B2B de Facturas (CSV/JSON → XML)

Proyecto de portafolio que simula un flujo real de integración **B2B (Business-to-Business)** entre dos empresas con sistemas incompatibles. La **Empresa A** genera facturas en formato **CSV** y **JSON**, mientras que la **Empresa B** solo recibe documentos **XML** a través de una **API REST**.

El sistema lee los archivos de entrada, aplica reglas de negocio (validación de datos), transforma los registros válidos a XML, los transmite por HTTP POST, registra la auditoría en logs y se despliega con **Docker Compose**.

---

##  Tecnologías utilizadas
* **Python 3.11** (lógica de integración y transformación)
* **Flask** (API REST receptora)
* **Requests** (cliente HTTP)
* **XML (`ElementTree`), JSON y CSV** (ingesta y transformación de datos)
* **Logging** (auditoría y trazabilidad de errores)
* **Docker & Docker Compose** (contenedorización y orquestación)

---

##  Estructura del proyecto
```text
mini-edi/
├── facturas.csv          # Datos de entrada en CSV (incluye pedido 1003 sin RFC)
├── facturas.json         # Datos de entrada en JSON (incluye pedido 2002 con monto negativo)
├── integrador.py         # Script ETL: lee, valida, transforma a XML y envía por API REST
├── receptor_b.py         # Servidor Flask que simula la API REST de la Empresa B
├── requirements.txt      # Dependencias de Python
├── Dockerfile            # Imagen base del proyecto
├── docker-compose.yml    # Orquestación de ambos servicios y red interna
├── .dockerignore
├── .gitignore
└── README.md