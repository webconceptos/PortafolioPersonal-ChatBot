const API_URL = 'http://localhost:8000/api';

let currentSessionId = null;
let currentConfig = {
    temperature: 0.7,
    max_tokens: 1000,
    top_p: 1.0,
    frequency_penalty: 0.0,
    presence_penalty: 0.0
};
let currentProvider = 'openai';

document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
    loadSessions();
});

function initializeEventListeners() {
    const sendButton = document.getElementById('send-button');
    const chatInput = document.getElementById('chat-input');
    const saveConfigButton = document.getElementById('save-config');
    
    sendButton.addEventListener('click', sendMessage);
    chatInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    saveConfigButton.addEventListener('click', saveConfiguration);
    
    document.getElementById('llm-provider').addEventListener('change', function(e) {
        currentProvider = e.target.value;
    });
    
    const rangeInputs = ['temperature', 'max-tokens', 'top-p', 'frequency-penalty', 'presence-penalty'];
    rangeInputs.forEach(id => {
        const input = document.getElementById(id);
        const valueSpan = document.getElementById(id.replace('-', '') + '-value');
        if (id === 'max-tokens') {
            const valueSpan = document.getElementById('tokens-value');
            input.addEventListener('input', function() {
                valueSpan.textContent = this.value;
                currentConfig.max_tokens = parseInt(this.value);
            });
        } else if (id === 'top-p') {
            const valueSpan = document.getElementById('topp-value');
            input.addEventListener('input', function() {
                valueSpan.textContent = this.value;
                currentConfig.top_p = parseFloat(this.value);
            });
        } else if (id === 'frequency-penalty') {
            const valueSpan = document.getElementById('freq-value');
            input.addEventListener('input', function() {
                valueSpan.textContent = this.value;
                currentConfig.frequency_penalty = parseFloat(this.value);
            });
        } else if (id === 'presence-penalty') {
            const valueSpan = document.getElementById('pres-value');
            input.addEventListener('input', function() {
                valueSpan.textContent = this.value;
                currentConfig.presence_penalty = parseFloat(this.value);
            });
        } else if (id === 'temperature') {
            const valueSpan = document.getElementById('temp-value');
            input.addEventListener('input', function() {
                valueSpan.textContent = this.value;
                currentConfig.temperature = parseFloat(this.value);
            });
        }
    });
}

async function sendMessage() {
    const chatInput = document.getElementById('chat-input');
    const message = chatInput.value.trim();
    
    if (!message) return;
    
    addMessageToChat('user', message);
    chatInput.value = '';
    
    const loadingMessage = addLoadingMessage();
    
    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                message: message,
                llm_provider: currentProvider,
                config: currentConfig
            })
        });
        
        const data = await response.json();
        
        removeLoadingMessage(loadingMessage);
        
        if (data.error) {
            addMessageToChat('assistant', 'Error: ' + data.error);
        } else {
            currentSessionId = data.session_id;
            document.getElementById('current-session').textContent = currentSessionId.substring(0, 8) + '...';
            addMessageToChat('assistant', data.response);
        }
    } catch (error) {
        removeLoadingMessage(loadingMessage);
        addMessageToChat('assistant', 'Error de conexión: ' + error.message);
    }
}

function addMessageToChat(role, content) {
    const messagesContainer = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;
    
    messageDiv.appendChild(contentDiv);
    messagesContainer.appendChild(messageDiv);
    
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function addLoadingMessage() {
    const messagesContainer = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message assistant-message';
    messageDiv.id = 'loading-message';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = '<div class="loading"></div> Pensando...';
    
    messageDiv.appendChild(contentDiv);
    messagesContainer.appendChild(messageDiv);
    
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    
    return messageDiv;
}

function removeLoadingMessage(loadingMessage) {
    if (loadingMessage && loadingMessage.parentNode) {
        loadingMessage.parentNode.removeChild(loadingMessage);
    }
}

async function saveConfiguration() {
    if (!currentSessionId) {
        alert('Primero debes iniciar una conversación');
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/config`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                llm_provider: currentProvider,
                config: currentConfig
            })
        });
        
        const data = await response.json();
        
        if (data.error) {
            alert('Error: ' + data.error);
        } else {
            alert('Configuración guardada correctamente');
        }
    } catch (error) {
        alert('Error de conexión: ' + error.message);
    }
}

async function loadSessions() {
    try {
        const response = await fetch(`${API_URL}/sessions`);
        const data = await response.json();
        
        const sessionsList = document.getElementById('sessions-list');
        sessionsList.innerHTML = '';
        
        if (data.sessions && data.sessions.length > 0) {
            data.sessions.forEach(session => {
                const sessionDiv = document.createElement('div');
                sessionDiv.className = 'session-item';
                sessionDiv.innerHTML = `
                    <div><strong>${session.session_id.substring(0, 8)}...</strong></div>
                    <div style="font-size: 0.85rem; color: #888;">
                        ${session.llm_provider} - ${new Date(session.created_at).toLocaleDateString()}
                    </div>
                `;
                sessionDiv.addEventListener('click', () => loadSession(session.session_id));
                sessionsList.appendChild(sessionDiv);
            });
        } else {
            sessionsList.innerHTML = '<p class="text-muted">No hay sesiones anteriores</p>';
        }
    } catch (error) {
        console.error('Error loading sessions:', error);
    }
}

async function loadSession(sessionId) {
    try {
        const response = await fetch(`${API_URL}/session/${sessionId}`);
        const data = await response.json();
        
        if (data.error) {
            alert('Error: ' + data.error);
            return;
        }
        
        currentSessionId = sessionId;
        document.getElementById('current-session').textContent = sessionId.substring(0, 8) + '...';
        
        const messagesContainer = document.getElementById('chat-messages');
        messagesContainer.innerHTML = '';
        
        data.messages.forEach(msg => {
            addMessageToChat(msg.role, msg.content);
        });
        
        if (data.session) {
            currentProvider = data.session.llm_provider;
            document.getElementById('llm-provider').value = currentProvider;
            
            document.getElementById('temperature').value = data.session.temperature;
            document.getElementById('temp-value').textContent = data.session.temperature;
            currentConfig.temperature = parseFloat(data.session.temperature);
            
            document.getElementById('max-tokens').value = data.session.max_tokens;
            document.getElementById('tokens-value').textContent = data.session.max_tokens;
            currentConfig.max_tokens = parseInt(data.session.max_tokens);
            
            document.getElementById('top-p').value = data.session.top_p;
            document.getElementById('topp-value').textContent = data.session.top_p;
            currentConfig.top_p = parseFloat(data.session.top_p);
            
            document.getElementById('frequency-penalty').value = data.session.frequency_penalty;
            document.getElementById('freq-value').textContent = data.session.frequency_penalty;
            currentConfig.frequency_penalty = parseFloat(data.session.frequency_penalty);
            
            document.getElementById('presence-penalty').value = data.session.presence_penalty;
            document.getElementById('pres-value').textContent = data.session.presence_penalty;
            currentConfig.presence_penalty = parseFloat(data.session.presence_penalty);
        }
    } catch (error) {
        alert('Error de conexión: ' + error.message);
    }
}
