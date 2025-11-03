<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Chatbot RAG - Mi Portafolio</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">Mi Portafolio - Chatbot</div>
            <ul class="nav-menu">
                <li><a href="index.php">Inicio</a></li>
                <li><a href="upload.php">Cargar Documentos</a></li>
            </ul>
        </div>
    </nav>

    <div class="chat-container">
        <div class="chat-sidebar">
            <h3>Configuración del LLM</h3>
            
            <div class="config-section">
                <label for="llm-provider">Proveedor LLM</label>
                <select id="llm-provider">
                    <option value="openai">OpenAI (GPT-3.5)</option>
                    <option value="gemini">Google Gemini</option>
                    <option value="grok">Grok (xAI)</option>
                </select>
            </div>

            <div class="config-section">
                <label for="temperature">Temperatura: <span id="temp-value">0.7</span></label>
                <input type="range" id="temperature" min="0" max="1" step="0.1" value="0.7">
                <small>Controla la creatividad de las respuestas</small>
            </div>

            <div class="config-section">
                <label for="max-tokens">Max Tokens: <span id="tokens-value">1000</span></label>
                <input type="range" id="max-tokens" min="100" max="4000" step="100" value="1000">
                <small>Longitud máxima de la respuesta</small>
            </div>

            <div class="config-section">
                <label for="top-p">Top P: <span id="topp-value">1.0</span></label>
                <input type="range" id="top-p" min="0" max="1" step="0.1" value="1.0">
                <small>Nucleus sampling</small>
            </div>

            <div class="config-section">
                <label for="frequency-penalty">Frequency Penalty: <span id="freq-value">0.0</span></label>
                <input type="range" id="frequency-penalty" min="0" max="2" step="0.1" value="0.0">
                <small>Penaliza repeticiones</small>
            </div>

            <div class="config-section">
                <label for="presence-penalty">Presence Penalty: <span id="pres-value">0.0</span></label>
                <input type="range" id="presence-penalty" min="0" max="2" step="0.1" value="0.0">
                <small>Fomenta temas nuevos</small>
            </div>

            <button id="save-config" class="btn btn-primary">Guardar Configuración</button>

            <div class="sessions-section">
                <h3>Sesiones Anteriores</h3>
                <div id="sessions-list" class="sessions-list">
                    <p class="text-muted">Cargando sesiones...</p>
                </div>
            </div>
        </div>

        <div class="chat-main">
            <div class="chat-header">
                <h2>Chatbot con Búsqueda Semántica</h2>
                <p class="session-info">Sesión: <span id="current-session">Nueva sesión</span></p>
            </div>

            <div class="chat-messages" id="chat-messages">
                <div class="message assistant-message">
                    <div class="message-content">
                        ¡Hola! Soy un chatbot con búsqueda semántica. Puedo responder preguntas 
                        sobre los documentos que hayas cargado. ¿En qué puedo ayudarte?
                    </div>
                </div>
            </div>

            <div class="chat-input-container">
                <textarea id="chat-input" placeholder="Escribe tu pregunta aquí..." rows="3"></textarea>
                <button id="send-button" class="btn btn-primary">Enviar</button>
            </div>
        </div>
    </div>

    <script src="js/chatbot.js"></script>
</body>
</html>
