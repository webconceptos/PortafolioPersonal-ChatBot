const API_URL = 'http://localhost:8000/api';

let selectedFiles = [];

document.addEventListener('DOMContentLoaded', function() {
    initializeUpload();
    loadDocuments();
});

function initializeUpload() {
    const selectFilesButton = document.getElementById('select-files');
    const fileInput = document.getElementById('file-input');
    const uploadButton = document.getElementById('upload-button');
    
    selectFilesButton.addEventListener('click', () => {
        fileInput.click();
    });
    
    fileInput.addEventListener('change', function(e) {
        handleFileSelect(e.target.files);
    });
    
    uploadButton.addEventListener('click', uploadFiles);
    
    const uploadBox = document.querySelector('.upload-box');
    uploadBox.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadBox.style.borderColor = '#3498db';
    });
    
    uploadBox.addEventListener('dragleave', function() {
        uploadBox.style.borderColor = '#ddd';
    });
    
    uploadBox.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadBox.style.borderColor = '#ddd';
        handleFileSelect(e.dataTransfer.files);
    });
}

function handleFileSelect(files) {
    selectedFiles = Array.from(files);
    displaySelectedFiles();
    
    const uploadButton = document.getElementById('upload-button');
    uploadButton.style.display = selectedFiles.length > 0 ? 'block' : 'none';
}

function displaySelectedFiles() {
    const fileList = document.getElementById('file-list');
    fileList.innerHTML = '';
    
    if (selectedFiles.length === 0) {
        return;
    }
    
    selectedFiles.forEach((file, index) => {
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.innerHTML = `
            <div>
                <strong>${file.name}</strong>
                <span style="color: #888; margin-left: 1rem;">${formatFileSize(file.size)}</span>
            </div>
            <button onclick="removeFile(${index})" class="btn" style="background-color: #e74c3c; color: white; padding: 0.3rem 0.8rem;">Quitar</button>
        `;
        fileList.appendChild(fileItem);
    });
}

function removeFile(index) {
    selectedFiles.splice(index, 1);
    displaySelectedFiles();
    
    const uploadButton = document.getElementById('upload-button');
    uploadButton.style.display = selectedFiles.length > 0 ? 'block' : 'none';
}

async function uploadFiles() {
    const uploadButton = document.getElementById('upload-button');
    const uploadStatus = document.getElementById('upload-status');
    const provider = document.getElementById('embedding-provider').value;
    
    uploadButton.disabled = true;
    uploadStatus.innerHTML = '<div class="loading"></div> Subiendo archivos...';
    
    try {
        for (let i = 0; i < selectedFiles.length; i++) {
            const file = selectedFiles[i];
            const formData = new FormData();
            formData.append('file', file);
            formData.append('provider', provider);
            
            uploadStatus.innerHTML = `<div class="loading"></div> Procesando ${file.name} (${i + 1}/${selectedFiles.length})...`;
            
            const response = await fetch(`${API_URL}/upload`, {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (data.error) {
                uploadStatus.innerHTML = `<p style="color: #e74c3c;">Error al subir ${file.name}: ${data.error}</p>`;
                await new Promise(resolve => setTimeout(resolve, 2000));
            }
        }
        
        uploadStatus.innerHTML = '<p style="color: #27ae60;">¡Archivos subidos y procesados correctamente!</p>';
        selectedFiles = [];
        displaySelectedFiles();
        uploadButton.style.display = 'none';
        
        setTimeout(() => {
            uploadStatus.innerHTML = '';
            loadDocuments();
        }, 3000);
        
    } catch (error) {
        uploadStatus.innerHTML = `<p style="color: #e74c3c;">Error de conexión: ${error.message}</p>`;
    } finally {
        uploadButton.disabled = false;
    }
}

async function loadDocuments() {
    try {
        const response = await fetch(`${API_URL}/documents`);
        const data = await response.json();
        
        const documentsList = document.getElementById('documents-list');
        documentsList.innerHTML = '';
        
        if (data.documents && data.documents.length > 0) {
            data.documents.forEach(doc => {
                const docItem = document.createElement('div');
                docItem.className = 'document-item';
                docItem.innerHTML = `
                    <div>
                        <strong>${doc.original_filename}</strong>
                        <div style="font-size: 0.9rem; color: #888; margin-top: 0.3rem;">
                            ${formatFileSize(doc.file_size)} - 
                            ${new Date(doc.upload_date).toLocaleDateString()} - 
                            ${doc.processed ? '<span style="color: #27ae60;">Procesado ✓</span>' : '<span style="color: #f39c12;">Pendiente</span>'}
                        </div>
                    </div>
                `;
                documentsList.appendChild(docItem);
            });
        } else {
            documentsList.innerHTML = '<p class="text-muted">No hay documentos cargados aún</p>';
        }
    } catch (error) {
        console.error('Error loading documents:', error);
        document.getElementById('documents-list').innerHTML = '<p class="text-muted">Error al cargar documentos</p>';
    }
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}
