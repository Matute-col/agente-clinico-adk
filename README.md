🏥 Agente Clínico con Google ADK
📌 Descripción

Este proyecto implementa un agente clínico inteligente utilizando Google ADK, capaz de automatizar el cierre de turno de una clínica mediante la orquestación de múltiples herramientas externas (MCP).

El agente recibe instrucciones en lenguaje natural y ejecuta automáticamente un flujo completo que incluye:

Consulta de alertas sanitarias externas
Obtención de datos desde base de datos SQLite
Análisis de inventario y consumo
Cálculo de métricas operativas
Generación de reportes en formato Markdown
Escritura segura en filesystem

⚙️ Tecnologías utilizadas
Python
Google ADK
Modelo: gemini-2.5-flash
SQLite
pytest

🧠 Arquitectura del sistema
El sistema sigue un enfoque basado en agentes:

ADK (Agente) → Orquesta todo el flujo
MCP Base de datos → Consulta datos reales desde SQLite
MCP API externa → Consume API pública (disease.sh)
MCP Filesystem → Guarda reportes en /output
MCP Cálculo → Procesa métricas como ocupación y proyección de stock

📁 Estructura del proyecto
AGENTE-CLINICO-ADK/
├── agent/                # Definición del agente ADK
├── clinic_mcp/           # Tools (DB, API, filesystem, cálculos)
├── database/             # Base de datos SQLite
├── output/               # Reportes generados
├── tests/                # Tests automatizados
├── use_cases/            # Casos de uso
├── main.py               # Punto de entrada
├── .env.example          # Variables de entorno (plantilla)
├── requirements.txt      # Dependencias
└── README.md

📋 Requisitos previos
Python 3.10 o superior
pip
Entorno virtual (recomendado)

🚀 Instalación
Clonar el repositorio:
git clone <URL_DEL_REPOSITORIO>
cd agente-clinico-adk
Crear entorno virtual:
python -m venv .venv
Activar entorno:

Windows:

.venv\Scripts\activate

Mac/Linux:

source .venv/bin/activate
Instalar dependencias:
pip install -r requirements.txt

🔐 Variables de entorno
Crear un archivo .env basado en .env.example:

cp .env.example .env

Luego definir:

GOOGLE_API_KEY=your_api_key_here

⚠️ Importante:
El archivo .env no debe subirse al repositorio.

🗄️ Base de datos
El proyecto utiliza SQLite con datos reales.

Si necesitas inicializarla manualmente:

python database/setup_db.py

▶️ Ejecución del agente
Ejecutar:

python main.py

Ejemplo de entrada:

Dame el cierre del turno

El agente ejecutará automáticamente:

Consulta API externa
Consulta base de datos
Cálculo de ocupación
Proyección de stock
Generación de reporte
Escritura en /output

🧪 Testing
Ejecutar todos los tests:

python -m pytest -v

✔ Incluye:
Tests de éxito (happy path)
Tests de errores
Tests de seguridad

Total: 15 tests automatizados

🔒 Seguridad y decisiones técnicas
No se utiliza eval() en ningún punto del código
Validación de escritura restringida a /output
Protección contra path traversal
Manejo de errores sin romper flujo
Variables de entorno protegidas (.env no versionado)

✅ Cumplimiento de requerimientos
El proyecto cumple con:

Uso de Google ADK real
Orquestación de múltiples herramientas
Uso de datos reales (no hardcodeados)
Manejo de errores
Seguridad básica
Mínimo 15 tests automatizados

👨‍💻 Autor
Mateo Alejandro Bernal Cardona
Cel: 300 840 84 74 
mateobernalcardona@gmail.com