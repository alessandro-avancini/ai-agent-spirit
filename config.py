import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# --- Chaves de API ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# --- Configuração do Roteador de Modelos ---

# 1. Rótulos dos assuntos para o classificador de IA.
#    O modelo de IA classificará a entrada do usuário em uma dessas categorias.
SUBJECT_LABELS = [
    "geração de código e programação",
    "conhecimento geral e trivialidades",
    "escrita criativa e brainstorming",
    "conversa casual"
]

# 2. Mapeamento explícito de cada assunto para uma classe de API.
#    A chave DEVE corresponder a um rótulo em SUBJECT_LABELS.
#    O valor (string) é o nome da classe da implementação da API.
API_ROUTE_MAPPING = {
    "geração de código e programação": "OpenAIApi",
    "conhecimento geral e trivialidades": "GeminiApi",
    "escrita criativa e brainstorming": "GeminiApi",
    "conversa casual": "LocalLLMApi"
}

# --- Configuração do Modelo Local ---
# Altere esta seção para testar diferentes modelos locais.
LOCAL_MODEL_CONFIG = {
    # Biblioteca a ser usada. Opções: "llama.cpp", "ctransformers", "huggingface"
    # Por enquanto, apenas um placeholder.
    "library": "placeholder",
    # Caminho para o arquivo do modelo no seu sistema.
    "model_path": "/path/to/your/models/local-model.gguf",
    # Parâmetros específicos do modelo.
    "params": {
        "n_ctx": 4096,
        "n_gpu_layers": -1, # Tenta descarregar todas as camadas para a GPU
        "temperature": 0.7
    }
}

# --- Configuração da Base de Conhecimento (RAG) ---
KNOWLEDGE_BASE_PATH = "./knowledge_library/documents"
VECTOR_DB_PATH = "./database/vector_db"
EMBEDDING_MODEL_NAME = 'all-MiniLM-L6-v2' # Modelo de embedding popular e eficiente

# --- Configuração do Banco de Dados de Conversa ---
DATABASE_URL = "sqlite:///./database/conversation_history.db"