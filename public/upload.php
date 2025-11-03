<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cargar Documentos - Mi Portafolio</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">Mi Portafolio - Cargar Documentos</div>
            <ul class="nav-menu">
                <li><a href="index.php">Inicio</a></li>
                <li><a href="chatbot.php">Chatbot</a></li>
            </ul>
        </div>
    </nav>

    <div class="container upload-container">
        <h1>Cargar Documentos</h1>
        <p class="subtitle">Sube documentos para alimentar la base de conocimiento del chatbot</p>

        <div class="upload-section">
            <div class="config-section" style="margin-bottom: 2rem;">
                <label for="embedding-provider">Proveedor de Embeddings (debe coincidir con el LLM del chatbot)</label>
                <select id="embedding-provider" style="width: 100%; padding: 0.5rem; border: 1px solid #ddd; border-radius: 5px;">
                    <option value="openai">OpenAI</option>
                    <option value="gemini">Google Gemini</option>
                    <option value="grok">Grok (xAI - usa embeddings OpenAI)</option>
                </select>
                <small style="display: block; margin-top: 0.5rem; color: #888;">
                    Los documentos se procesarán con este proveedor de embeddings. Debes usar el mismo en el chatbot.
                </small>
            </div>
            
            <div class="upload-box">
                <div class="upload-icon">📁</div>
                <h3>Arrastra archivos aquí o haz clic para seleccionar</h3>
                <p>Formatos soportados: PDF, TXT, DOCX</p>
                <input type="file" id="file-input" accept=".pdf,.txt,.docx" multiple style="display: none;">
                <button id="select-files" class="btn btn-primary">Seleccionar Archivos</button>
            </div>

            <div id="file-list" class="file-list"></div>

            <button id="upload-button" class="btn btn-success" style="display: none;">Subir Documentos</button>
            <div id="upload-status" class="upload-status"></div>
        </div>

        <div class="documents-section">
            <h2>Documentos Cargados</h2>
            <div id="documents-list" class="documents-list">
                <p class="text-muted">Cargando documentos...</p>
            </div>
        </div>
    </div>

    <script src="js/upload.js"></script>
</body>
</html>
