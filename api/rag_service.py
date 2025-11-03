import os
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document
from langchain_core.messages import HumanMessage, AIMessage
import docx

class RAGService:
    def __init__(self):
        self.base_directory = "uploads/chroma_db"
        os.makedirs(self.base_directory, exist_ok=True)
        self.embeddings = None
        self.vectorstore = None
        self.current_provider = None
        self.vectorstores = {}
        
    def get_embeddings(self, provider='openai'):
        if provider == 'openai':
            return OpenAIEmbeddings(
                openai_api_key=os.getenv('OPENAI_API_KEY')
            )
        elif provider == 'gemini':
            return GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=os.getenv('GEMINI_API_KEY')
            )
        else:
            return OpenAIEmbeddings(
                openai_api_key=os.getenv('OPENAI_API_KEY')
            )
    
    def get_llm(self, provider='openai', config=None):
        if config is None:
            config = {}
        
        temperature = float(config.get('temperature', 0.7))
        max_tokens = int(config.get('max_tokens', 1000))
        top_p = float(config.get('top_p', 1.0))
        frequency_penalty = float(config.get('frequency_penalty', 0.0))
        presence_penalty = float(config.get('presence_penalty', 0.0))
        
        if provider == 'openai':
            return ChatOpenAI(
                model_name="gpt-3.5-turbo",
                temperature=temperature,
                max_tokens=max_tokens,
                top_p=top_p,
                frequency_penalty=frequency_penalty,
                presence_penalty=presence_penalty,
                openai_api_key=os.getenv('OPENAI_API_KEY')
            )
        elif provider == 'gemini':
            return ChatGoogleGenerativeAI(
                model="gemini-1.5-flash",
                temperature=temperature,
                max_output_tokens=max_tokens,
                top_p=top_p,
                google_api_key=os.getenv('GEMINI_API_KEY')
            )
        elif provider == 'grok':
            return ChatOpenAI(
                model_name="grok-beta",
                temperature=temperature,
                max_tokens=max_tokens,
                top_p=top_p,
                frequency_penalty=frequency_penalty,
                presence_penalty=presence_penalty,
                openai_api_key=os.getenv('XAI_API_KEY'),
                openai_api_base="https://api.x.ai/v1"
            )
        else:
            return ChatOpenAI(
                model_name="gpt-3.5-turbo",
                temperature=temperature,
                max_tokens=max_tokens,
                openai_api_key=os.getenv('OPENAI_API_KEY')
            )
    
    def initialize_vectorstore(self, provider='openai'):
        if provider in self.vectorstores:
            self.vectorstore = self.vectorstores[provider]
            self.embeddings = self.vectorstore._embedding_function
            self.current_provider = provider
            return
        
        api_key = None
        if provider == 'openai':
            api_key = os.getenv('OPENAI_API_KEY')
            if not api_key:
                raise ValueError("OPENAI_API_KEY not configured")
        elif provider == 'gemini':
            api_key = os.getenv('GEMINI_API_KEY')
            if not api_key:
                raise ValueError("GEMINI_API_KEY not configured")
        elif provider == 'grok':
            api_key = os.getenv('OPENAI_API_KEY')
            if not api_key:
                raise ValueError("OPENAI_API_KEY required for Grok embeddings (using OpenAI-compatible embeddings)")
        
        persist_directory = os.path.join(self.base_directory, provider)
        os.makedirs(persist_directory, exist_ok=True)
        
        self.current_provider = provider
        self.embeddings = self.get_embeddings(provider)
        self.vectorstore = Chroma(
            persist_directory=persist_directory,
            embedding_function=self.embeddings
        )
        self.vectorstores[provider] = self.vectorstore
    
    def process_document(self, filepath, filename, provider='openai'):
        try:
            if self.embeddings is None or self.current_provider != provider:
                self.initialize_vectorstore(provider)
            
            documents = []
            
            if filename.endswith('.pdf'):
                loader = PyPDFLoader(filepath)
                documents = loader.load()
            elif filename.endswith('.txt'):
                loader = TextLoader(filepath)
                documents = loader.load()
            elif filename.endswith('.docx'):
                doc = docx.Document(filepath)
                text = '\n'.join([para.text for para in doc.paragraphs])
                documents = [Document(page_content=text, metadata={'source': filename})]
            
            if not documents:
                return False
            
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            splits = text_splitter.split_documents(documents)
            
            self.vectorstore.add_documents(splits)
            
            return True
        except Exception as e:
            print(f"Error processing document: {e}")
            return False
    
    def chat(self, message, session_id, llm_provider='openai', config=None, history=None):
        try:
            if self.vectorstore is None or self.current_provider != llm_provider:
                self.initialize_vectorstore(llm_provider)
            
            llm = self.get_llm(llm_provider, config)
            
            docs = self.vectorstore.similarity_search(message, k=3)
            
            context = "\n\n".join([doc.page_content for doc in docs])
            
            chat_history_text = ""
            if history and len(history) > 0:
                for msg in history[-6:]:
                    role = "Usuario" if msg['role'] == 'user' else "Asistente"
                    chat_history_text += f"{role}: {msg['content']}\n"
            
            system_message = f"""Eres un asistente útil que responde preguntas basándose en el siguiente contexto.
            
Contexto de los documentos:
{context}

Historial de conversación:
{chat_history_text}

Instrucciones:
- Responde basándote en el contexto proporcionado
- Si la información no está en el contexto, indícalo claramente
- Sé conciso pero completo
- Mantén un tono profesional y amigable"""
            
            messages = [
                HumanMessage(content=f"{system_message}\n\nPregunta del usuario: {message}")
            ]
            
            response = llm.invoke(messages)
            
            return response.content
            
        except Exception as e:
            print(f"Error in chat: {e}")
            return f"Lo siento, ocurrió un error: {str(e)}"
