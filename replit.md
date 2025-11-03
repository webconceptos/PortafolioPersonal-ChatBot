# Portafolio Personal con Chatbot RAG

## Descripción del Proyecto
Sistema completo de portafolio personal con chatbot avanzado que implementa RAG (Retrieval-Augmented Generation) para búsqueda semántica sobre documentos. Desarrollado con PHP para el frontend y Python (Flask + LangChain) para el backend.

## Estado Actual
**Última actualización:** 2025-11-03

### Completado
- ✅ Instalación de PHP 8.2 y Python 3.11
- ✅ Estructura de directorios del proyecto
- ✅ Base de datos PostgreSQL configurada con tablas para sesiones, mensajes y documentos
- ✅ API Python con Flask para RAG
- ✅ Sistema RAG con LangChain y ChromaDB
- ✅ Interfaz PHP del portafolio (home, proyectos, habilidades)
- ✅ Interfaz del chatbot con selector de LLM
- ✅ Panel de configuración de 5 parámetros LLM (temperatura, max_tokens, top_p, frequency_penalty, presence_penalty)
- ✅ Sistema de carga de documentos (PDF, TXT, DOCX)
- ✅ Persistencia de conversaciones en PostgreSQL
- ✅ Memoria contextual en sesiones
- ✅ Workflows configurados para PHP (puerto 5000) y Python API (puerto 8000)

## Arquitectura del Proyecto

### Frontend (PHP)
- **Servidor:** PHP 8.2 built-in server
- **Puerto:** 5000 (webview)
- **Páginas principales:**
  - `public/index.php` - Portafolio con proyectos y habilidades
  - `public/chatbot.php` - Interfaz del chatbot RAG
  - `public/upload.php` - Sistema de carga de documentos
- **Assets:**
  - `public/css/style.css` - Estilos personalizados
  - `public/js/chatbot.js` - Lógica del chatbot
  - `public/js/upload.js` - Gestión de uploads

### Backend (Python)
- **Framework:** Flask
- **Puerto:** 8000
- **Componentes:**
  - `api/app.py` - API REST con endpoints para chat, upload, sesiones
  - `api/rag_service.py` - Servicio RAG usando LangChain y ChromaDB
  - `api/db_service.py` - Servicio de persistencia en PostgreSQL
- **Tecnologías:**
  - LangChain para orquestación RAG
  - ChromaDB para base de datos vectorial
  - OpenAI, Gemini, xAI SDKs

### Base de Datos
- **PostgreSQL:**
  - `chat_sessions` - Sesiones con configuración de LLM
  - `chat_messages` - Historial de mensajes
  - `uploaded_documents` - Registro de documentos
- **ChromaDB:** 
  - Almacena embeddings vectoriales
  - Ubicación: `uploads/chroma_db/`

## Características Principales

### 1. Chatbot RAG Avanzado
- Búsqueda semántica sobre documentos cargados
- Soporte para múltiples LLMs:
  - OpenAI GPT-3.5
  - Google Gemini 1.5
  - Grok (xAI)
- Configuración dinámica de 5 parámetros del LLM
- Memoria contextual que mantiene historial de chat

### 2. Sistema de Documentos
- Upload de PDF, TXT, DOCX
- Procesamiento automático y vectorización
- Interfaz drag-and-drop
- Historial de documentos procesados

### 3. Persistencia y Sesiones
- Todas las conversaciones se guardan en PostgreSQL
- Sesiones recuperables desde la interfaz
- Configuración persistente por sesión

## Configuración del Entorno

### Variables de Entorno Requeridas
```
DATABASE_URL, PGHOST, PGPORT, PGUSER, PGPASSWORD, PGDATABASE
```

### Claves API Opcionales (una o más necesarias)
```
OPENAI_API_KEY - Para GPT-3.5
GEMINI_API_KEY - Para Gemini
XAI_API_KEY - Para Grok
```

## Workflows Configurados

### 1. PHP Server (php-server)
```bash
php -S 0.0.0.0:5000 -t public
```
- Puerto: 5000
- Output: webview
- Sirve el frontend del portafolio

### 2. Python API (python-api)
```bash
cd api && python app.py
```
- Puerto: 8000
- Output: console
- API REST para RAG y gestión de datos

## Endpoints API

### Chat
- `POST /api/chat` - Enviar mensaje (con session_id, message, llm_provider, config)
- `GET /api/sessions` - Listar sesiones
- `GET /api/session/<id>` - Obtener sesión específica
- `POST /api/config` - Actualizar configuración LLM

### Documentos
- `POST /api/upload` - Subir documento
- `GET /api/documents` - Listar documentos

### Salud
- `GET /api/health` - Estado de la API

## Dependencias Instaladas

### Python
- flask, flask-cors
- langchain, langchain-community, langchain-openai, langchain-google-genai
- chromadb
- pypdf, python-docx
- psycopg2-binary
- python-dotenv

### PHP
- PHP 8.2 con Composer

## Estructura de Directorios
```
/
├── api/                    # Backend Python
├── public/                 # Frontend PHP
│   ├── css/
│   ├── js/
│   ├── index.php
│   ├── chatbot.php
│   └── upload.php
├── database/               # Schema SQL
├── uploads/
│   ├── documents/          # Archivos subidos
│   └── chroma_db/          # Base vectorial
├── .env
├── .gitignore
└── README.md
```

## Notas de Desarrollo

### Cambios Recientes
- Migrado de ConversationalRetrievalChain (deprecado) a implementación RAG manual
- Ajustados puertos: PHP en 5000, API en 8000
- Configurados workflows para ambos servicios
- Implementada búsqueda semántica con similarity_search de ChromaDB
- **CRÍTICO:** Implementadas colecciones ChromaDB separadas por proveedor para evitar mezclar embeddings de diferentes dimensiones
- Agregado selector de proveedor de embeddings en la interfaz de carga de documentos
- Validación de claves API antes de procesar documentos

### Problemas Conocidos
- Las claves API deben configurarse antes de usar el chatbot
- ChromaDB se inicializa con el primer documento cargado
- El sistema usa el desarrollo server de Flask (no para producción)
- **IMPORTANTE:** Debes cargar documentos con el mismo proveedor que usarás en el chatbot. Cada proveedor mantiene su propia colección de embeddings.
- Grok requiere OPENAI_API_KEY además de XAI_API_KEY porque usa embeddings compatibles con OpenAI

## Próximos Pasos Potenciales
1. Agregar más formatos de documentos
2. Implementar OCR para imágenes
3. Múltiples colecciones por proyecto
4. System prompts personalizables
5. Analytics del chatbot
6. Exportación de conversaciones
