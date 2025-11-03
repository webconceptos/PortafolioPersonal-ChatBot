<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Portafolio - RAG Chatbot</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand">Mi Portafolio</div>
            <ul class="nav-menu">
                <li><a href="#inicio">Inicio</a></li>
                <li><a href="#proyectos">Proyectos</a></li>
                <li><a href="#habilidades">Habilidades</a></li>
                <li><a href="chatbot.php" class="btn-chatbot">Chatbot</a></li>
                <li><a href="upload.php" class="btn-upload">Cargar Documentos</a></li>
            </ul>
        </div>
    </nav>

    <section id="inicio" class="hero">
        <div class="container">
            <h1>Bienvenido a Mi Portafolio</h1>
            <p class="hero-subtitle">Desarrollador Full Stack con experiencia en IA y RAG</p>
            <p class="hero-description">
                Este portafolio incluye un chatbot inteligente con búsqueda semántica 
                que puede responder preguntas sobre documentos cargados utilizando 
                tecnologías como LangChain, ChromaDB y múltiples LLMs.
            </p>
            <div class="cta-buttons">
                <a href="chatbot.php" class="btn btn-primary">Probar Chatbot</a>
                <a href="#proyectos" class="btn btn-secondary">Ver Proyectos</a>
            </div>
        </div>
    </section>

    <section id="proyectos" class="projects">
        <div class="container">
            <h2>Proyectos Destacados</h2>
            <div class="project-grid">
                <div class="project-card">
                    <h3>Sistema RAG Chatbot</h3>
                    <p>Chatbot inteligente con búsqueda semántica usando LangChain y ChromaDB. 
                       Soporta múltiples LLMs: OpenAI, Gemini y Grok.</p>
                    <div class="project-tags">
                        <span class="tag">Python</span>
                        <span class="tag">LangChain</span>
                        <span class="tag">ChromaDB</span>
                        <span class="tag">PHP</span>
                    </div>
                </div>
                <div class="project-card">
                    <h3>Base de Datos Vectorial</h3>
                    <p>Implementación de búsqueda semántica con embeddings y recuperación 
                       de información contextual.</p>
                    <div class="project-tags">
                        <span class="tag">Vector DB</span>
                        <span class="tag">Embeddings</span>
                        <span class="tag">AI</span>
                    </div>
                </div>
                <div class="project-card">
                    <h3>Procesamiento de Documentos</h3>
                    <p>Sistema de carga y procesamiento de documentos PDF, TXT y DOCX 
                       para alimentar la base de conocimiento.</p>
                    <div class="project-tags">
                        <span class="tag">NLP</span>
                        <span class="tag">Document Processing</span>
                        <span class="tag">API</span>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section id="habilidades" class="skills">
        <div class="container">
            <h2>Habilidades Técnicas</h2>
            <div class="skills-grid">
                <div class="skill-category">
                    <h3>Backend</h3>
                    <ul>
                        <li>Python (Flask, LangChain)</li>
                        <li>PHP 8.x</li>
                        <li>PostgreSQL</li>
                        <li>REST APIs</li>
                    </ul>
                </div>
                <div class="skill-category">
                    <h3>Frontend</h3>
                    <ul>
                        <li>HTML5 / CSS3</li>
                        <li>JavaScript</li>
                        <li>Responsive Design</li>
                        <li>UI/UX</li>
                    </ul>
                </div>
                <div class="skill-category">
                    <h3>IA & ML</h3>
                    <ul>
                        <li>LangChain</li>
                        <li>ChromaDB</li>
                        <li>OpenAI API</li>
                        <li>Google Gemini</li>
                        <li>RAG Systems</li>
                    </ul>
                </div>
                <div class="skill-category">
                    <h3>Herramientas</h3>
                    <ul>
                        <li>Git</li>
                        <li>Docker</li>
                        <li>Composer</li>
                        <li>pip/uv</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <footer>
        <div class="container">
            <p>&copy; 2024 Mi Portafolio. Sistema RAG con múltiples LLMs.</p>
        </div>
    </footer>
</body>
</html>
