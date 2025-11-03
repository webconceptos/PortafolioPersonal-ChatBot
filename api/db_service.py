import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

class DatabaseService:
    def __init__(self):
        self.connection_string = os.getenv('DATABASE_URL')
    
    def get_connection(self):
        return psycopg2.connect(self.connection_string)
    
    def create_session(self, session_id, llm_provider, config):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO chat_sessions (
                    session_id, llm_provider, temperature, max_tokens, 
                    top_p, frequency_penalty, presence_penalty
                ) VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (session_id) DO NOTHING
            """, (
                session_id,
                llm_provider,
                config.get('temperature', 0.7),
                config.get('max_tokens', 1000),
                config.get('top_p', 1.0),
                config.get('frequency_penalty', 0.0),
                config.get('presence_penalty', 0.0)
            ))
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    
    def save_message(self, session_id, role, content):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO chat_messages (session_id, role, content)
                VALUES (%s, %s, %s)
            """, (session_id, role, content))
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    
    def get_conversation_history(self, session_id):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cursor.execute("""
                SELECT role, content, timestamp
                FROM chat_messages
                WHERE session_id = %s
                ORDER BY timestamp ASC
            """, (session_id,))
            messages = cursor.fetchall()
            return [dict(msg) for msg in messages]
        finally:
            cursor.close()
            conn.close()
    
    def get_session(self, session_id):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cursor.execute("""
                SELECT * FROM chat_sessions WHERE session_id = %s
            """, (session_id,))
            session = cursor.fetchone()
            return dict(session) if session else None
        finally:
            cursor.close()
            conn.close()
    
    def get_all_sessions(self):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cursor.execute("""
                SELECT session_id, llm_provider, created_at, updated_at
                FROM chat_sessions
                ORDER BY updated_at DESC
                LIMIT 50
            """)
            sessions = cursor.fetchall()
            return [dict(session) for session in sessions]
        finally:
            cursor.close()
            conn.close()
    
    def update_session_config(self, session_id, llm_provider, config):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                UPDATE chat_sessions
                SET llm_provider = %s,
                    temperature = %s,
                    max_tokens = %s,
                    top_p = %s,
                    frequency_penalty = %s,
                    presence_penalty = %s,
                    updated_at = CURRENT_TIMESTAMP
                WHERE session_id = %s
            """, (
                llm_provider,
                config.get('temperature', 0.7),
                config.get('max_tokens', 1000),
                config.get('top_p', 1.0),
                config.get('frequency_penalty', 0.0),
                config.get('presence_penalty', 0.0),
                session_id
            ))
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    
    def save_document(self, file_info):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO uploaded_documents (
                    filename, original_filename, file_path, file_size
                ) VALUES (%s, %s, %s, %s)
            """, (
                file_info['filename'],
                file_info['original_filename'],
                file_info['filepath'],
                file_info['size']
            ))
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    
    def mark_document_processed(self, filename):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                UPDATE uploaded_documents
                SET processed = TRUE
                WHERE filename = %s
            """, (filename,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    
    def get_all_documents(self):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cursor.execute("""
                SELECT original_filename, file_size, upload_date, processed
                FROM uploaded_documents
                ORDER BY upload_date DESC
            """)
            documents = cursor.fetchall()
            return [dict(doc) for doc in documents]
        finally:
            cursor.close()
            conn.close()
