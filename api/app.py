import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from rag_service import RAGService
from db_service import DatabaseService
import uuid

app = Flask(__name__)
CORS(app)

rag_service = RAGService()
db_service = DatabaseService()

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': 'API is running'})

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        session_id = data.get('session_id')
        message = data.get('message')
        llm_provider = data.get('llm_provider', 'openai')
        config = data.get('config', {})
        
        if not session_id:
            session_id = str(uuid.uuid4())
            db_service.create_session(session_id, llm_provider, config)
        
        db_service.save_message(session_id, 'user', message)
        
        history = db_service.get_conversation_history(session_id)
        
        response = rag_service.chat(
            message=message,
            session_id=session_id,
            llm_provider=llm_provider,
            config=config,
            history=history
        )
        
        db_service.save_message(session_id, 'assistant', response)
        
        return jsonify({
            'response': response,
            'session_id': session_id
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload', methods=['POST'])
def upload_document():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        provider = request.form.get('provider', 'openai')
        
        filename = str(uuid.uuid4()) + '_' + file.filename
        filepath = os.path.join('uploads/documents', filename)
        file.save(filepath)
        
        file_info = {
            'filename': filename,
            'original_filename': file.filename,
            'filepath': filepath,
            'size': os.path.getsize(filepath)
        }
        
        db_service.save_document(file_info)
        
        success = rag_service.process_document(filepath, file.filename, provider)
        
        if success:
            db_service.mark_document_processed(filename)
            return jsonify({
                'message': 'Document uploaded and processed successfully',
                'filename': filename
            })
        else:
            return jsonify({'error': 'Failed to process document'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sessions', methods=['GET'])
def get_sessions():
    try:
        sessions = db_service.get_all_sessions()
        return jsonify({'sessions': sessions})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/session/<session_id>', methods=['GET'])
def get_session(session_id):
    try:
        session = db_service.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        messages = db_service.get_conversation_history(session_id)
        return jsonify({
            'session': session,
            'messages': messages
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/documents', methods=['GET'])
def get_documents():
    try:
        documents = db_service.get_all_documents()
        return jsonify({'documents': documents})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/config', methods=['POST'])
def update_config():
    try:
        data = request.json
        session_id = data.get('session_id')
        llm_provider = data.get('llm_provider')
        config = data.get('config', {})
        
        db_service.update_session_config(session_id, llm_provider, config)
        
        return jsonify({'message': 'Configuration updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    os.makedirs('uploads/documents', exist_ok=True)
    app.run(host='0.0.0.0', port=8000, debug=True)
