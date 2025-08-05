import os
import chromadb
from chromadb.utils import embedding_functions
from config import KNOWLEDGE_BASE_PATH, VECTOR_DB_PATH, EMBEDDING_MODEL_NAME

# Importadores de documentos (instale pypdf se precisar)
try:
    from langchain_community.document_loaders import PyPDFLoader, TextLoader
except ImportError:
    print("AVISO: Langchain não instalado. A indexação de documentos será limitada.")
    PyPDFLoader = TextLoader = None


class KnowledgeBase:
    """Gerencia a indexação e busca em uma base de conhecimento vetorial (RAG)."""

    def __init__(self):
        self.collection_name = "knowledge_collection"

        # Configura o cliente do ChromaDB
        self.client = chromadb.PersistentClient(path=VECTOR_DB_PATH)

        # Configura a função de embedding usando sentence-transformers
        self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=EMBEDDING_MODEL_NAME
        )

        # Obtém ou cria a coleção
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_function
        )

    def index_documents(self):
        """Lê documentos da pasta, processa e os armazena no ChromaDB."""
        if not PyPDFLoader:
            print("ERRO: Bibliotecas de carregamento de documentos não encontradas.")
            return

        print("Iniciando processo de indexação de documentos...")
        for filename in os.listdir(KNOWLEDGE_BASE_PATH):
            filepath = os.path.join(KNOWLEDGE_BASE_PATH, filename)

            # Verifica se o documento já foi indexado para evitar duplicatas
            if self._is_document_indexed(filename):
                print(f"Documento '{filename}' já está indexado. Pulando.")
                continue

            print(f"Processando e indexando '{filename}'...")
            try:
                if filename.endswith(".pdf"):
                    loader = PyPDFLoader(filepath)
                elif filename.endswith(".txt"):
                    loader = TextLoader(filepath)
                else:
                    print(f"Formato de arquivo não suportado para '{filename}'. Pulando.")
                    continue

                documents = loader.load_and_split()

                # Prepara para adicionar ao ChromaDB
                docs_to_add = [doc.page_content for doc in documents]
                metadatas = [{"source": filename} for _ in documents]
                ids = [f"{filename}_{i}" for i in range(len(documents))]

                self.collection.add(documents=docs_to_add, metadatas=metadatas, ids=ids)
                print(f"'{filename}' indexado com sucesso.")

            except Exception as e:
                print(f"Erro ao processar o arquivo '{filename}': {e}")

    def _is_document_indexed(self, filename: str) -> bool:
        """Verifica se algum chunk de um documento já existe na coleção."""
        results = self.collection.get(where={"source": filename}, limit=1)
        return len(results['ids']) > 0

    def retrieve_context(self, query: str, n_results: int = 3) -> str:
        """
        Busca na base de conhecimento por contexto relevante para a query.

        Returns:
            str: Uma string contendo o contexto concatenado.
        """
        print(f"Buscando contexto para: '{query[:50]}...'")
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )

        retrieved_docs = results['documents'][0]
        if not retrieved_docs:
            print("Nenhum contexto relevante encontrado na base de conhecimento.")
            return ""

        context_str = "\n".join(retrieved_docs)
        print("Contexto recuperado com sucesso.")
        return context_str