from agent.core_agent import CoreAgent
from components.knowledge_base import KnowledgeBase

def main():
    """Ponto de entrada principal da aplicação."""
    print("Inicializando o agente de IA...")

    # Primeira etapa: Indexar a base de conhecimento (se necessário)
    # Em uma aplicação real, isso pode ser um processo separado ou feito sob demanda.
    print("Verificando e indexando a base de conhecimento...")
    knowledge_base = KnowledgeBase()
    knowledge_base.index_documents()
    print("Indexação concluída.")

    # Inicializa e executa o agente principal
    agent = CoreAgent()
    agent.run()

if __name__ == "__main__":
    main()