# Portafolio Personal con Chatbot RAG

Sistema completo de portafolio personal con un chatbot avanzado que utiliza RAG (Retrieval-Augmented Generation) para búsqueda semántica sobre documentos cargados.

## 🚀 Características

### Portafolio
- **Página principal** con secciones de inicio, proyectos y habilidades
- **Diseño responsivo** y moderno con CSS personalizado
- **Navegación intuitiva** entre secciones

### Chatbot RAG Avanzado
- **Búsqueda semántica** sobre documentos cargados usando ChromaDB
- **Múltiples LLMs configurables**:
  - OpenAI (GPT-3.5)
  - Google Gemini
  - Grok (xAI)
- **Configuración de parámetros del LLM**:
  - Temperatura
  - Max Tokens
  - Top P
  - Frequency Penalty
  - Presence Penalty
- **Persistencia de conversaciones** en PostgreSQL
- **Memoria contextual** que mantiene el historial de chat
- **Sesiones guardadas** con capacidad de cargar conversaciones previas

### Sistema de Documentos
- **Carga de documentos** en formatos PDF, TXT y DOCX
- **Procesamiento automático** para vectorización
- **Interfaz drag-and-drop** para facilitar la carga
- **Historial de documentos** cargados

## 🏗️ Arquitectura

### Frontend (PHP)
- **Servidor**: PHP 8.2
- **Puerto**: 5000
- **Tecnologías**: HTML5, CSS3, JavaScript vanilla
- **Páginas**:
  - `index.php` - Portafolio principal
  - `chatbot.php` - Interfaz del chatbot
  - `upload.php` - Carga de documentos

### Backend (Python)
- **Framework**: Flask
- **Puerto**: 8000
- **Tecnologías principales**:
  - LangChain para orquestación RAG
  - ChromaDB para base de datos vectorial
  - PostgreSQL para persistencia
  - OpenAI, Gemini y xAI SDKs

### Base de Datos
- **PostgreSQL** para:
  - Sesiones de chat
  - Historial de mensajes
  - Documentos cargados
- **ChromaDB** para:
  - Embeddings vectoriales
  - Búsqueda semántica

## 📋 Requisitos

### Claves API Necesarias
Para usar el chatbot, necesitas al menos una de las siguientes claves API:
- `OPENAI_API_KEY` - Para usar GPT-3.5
- `GEMINI_API_KEY` - Para usar Google Gemini
- `XAI_API_KEY` - Para usar Grok

### Variables de Entorno
El sistema utiliza las siguientes variables (configuradas automáticamente):
- `DATABASE_URL` - Conexión a PostgreSQL
- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE` - Configuración de BD

## 🚀 Uso

### 1. Cargar Documentos
1. Ve a la página "Cargar Documentos"
2. Arrastra o selecciona archivos (PDF, TXT, DOCX)
3. Los documentos se procesarán automáticamente
4. Se crearán embeddings para búsqueda semántica

### 2. Usar el Chatbot
1. Ve a la página "Chatbot"
2. Selecciona el proveedor LLM que prefieras
3. Ajusta los parámetros del modelo según tus necesidades
4. Haz preguntas sobre los documentos cargados
5. El chatbot usará búsqueda semántica para encontrar información relevante

### 3. Configurar el LLM
- **Temperatura**: Controla la creatividad (0 = determinista, 1 = creativo)
- **Max Tokens**: Longitud máxima de la respuesta
- **Top P**: Nucleus sampling para diversidad
- **Frequency Penalty**: Reduce repeticiones
- **Presence Penalty**: Fomenta temas nuevos

### 4. Gestionar Sesiones
- Cada conversación se guarda automáticamente
- Puedes cargar sesiones anteriores desde la barra lateral
- El historial completo se mantiene para contexto

## 📁 Estructura del Proyecto

```
.
├── api/
│   ├── app.py              # API Flask principal
│   ├── rag_service.py      # Servicio RAG con LangChain
│   └── db_service.py       # Servicio de base de datos
├── public/
│   ├── index.php           # Página principal del portafolio
│   ├── chatbot.php         # Interfaz del chatbot
│   ├── upload.php          # Página de carga de documentos
│   ├── css/
│   │   └── style.css       # Estilos personalizados
│   └── js/
│       ├── chatbot.js      # Lógica del chatbot
│       └── upload.js       # Lógica de carga de archivos
├── database/
│   └── schema.sql          # Schema de PostgreSQL
├── uploads/
│   ├── documents/          # Documentos cargados
│   └── chroma_db/          # Base de datos vectorial
└── README.md
```

## 🔧 Endpoints API

### Chat
- **POST** `/api/chat` - Enviar mensaje al chatbot
- **GET** `/api/sessions` - Obtener todas las sesiones
- **GET** `/api/session/<id>` - Obtener sesión específica
- **POST** `/api/config` - Actualizar configuración del LLM

### Documentos
- **POST** `/api/upload` - Subir y procesar documento
- **GET** `/api/documents` - Listar documentos cargados

### Salud
- **GET** `/api/health` - Verificar estado de la API

## 🎨 Características de la Interfaz

- **Diseño moderno** con gradientes y sombras
- **Interfaz responsiva** para móviles y escritorio
- **Animaciones suaves** en interacciones
- **Indicadores de carga** para feedback visual
- **Código de colores** para diferentes tipos de mensajes
- **Panel lateral configurable** para ajustes del LLM

## 🔒 Seguridad

- Las claves API se gestionan como secretos de entorno
- Las sesiones se almacenan con IDs únicos (UUID)
- Validación de archivos en el upload
- CORS configurado para el API
- Sin exposición de claves en el frontend

## 📝 Notas Técnicas

### RAG (Retrieval-Augmented Generation)
El sistema implementa RAG de la siguiente manera:
1. Los documentos se dividen en chunks de 1000 caracteres
2. Se crean embeddings vectoriales con el modelo seleccionado (OpenAI/Gemini/Grok)
3. Los embeddings se almacenan en ChromaDB en colecciones separadas por proveedor
4. Cada proveedor tiene su propio directorio para evitar mezclar dimensiones:
   - OpenAI: 1536 dimensiones en `uploads/chroma_db/openai/`
   - Gemini: 768 dimensiones en `uploads/chroma_db/gemini/`
   - Grok: Embeddings compatibles con OpenAI en `uploads/chroma_db/grok/`
5. Al hacer una pregunta, se buscan los 3 chunks más similares en la colección del proveedor activo
6. Se construye un prompt con el contexto relevante
7. El LLM genera una respuesta basada en el contexto

### Memoria Contextual
- Se mantienen las últimas 6 interacciones en memoria
- El historial completo se guarda en PostgreSQL
- La memoria se carga al recuperar sesiones anteriores

## 🚧 Desarrollo Futuro

Posibles mejoras para futuras versiones:
- Soporte para más formatos de documentos (Markdown, CSV, JSON)
- OCR para procesar imágenes
- Múltiples colecciones de documentos
- System prompts personalizables
- Analytics del chatbot
- Exportación de conversaciones

## 📄 Licencia

Este es un proyecto de demostración para portafolio personal.
