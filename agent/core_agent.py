from components.input_handler import InputHandler
from components.output_handler import OutputHandler
from components.model_router import ModelRouter
from components.knowledge_base import KnowledgeBase
from database.database_manager import DatabaseManager


class CoreAgent:
    """
    O agente orquestrador principal. Conecta todos os componentes
    para criar um fluxo de conversação.
    """

    def __init__(self):
        self.input_handler = InputHandler()
        self.output_handler = OutputHandler()
        self.model_router = ModelRouter()
        self.knowledge_base = KnowledgeBase()
        self.db_manager = DatabaseManager()

    def _build_prompt(self, user_input, conversation_history, retrieved_context):
        """Constrói o prompt final a ser enviado para o LLM."""

        prompt = f"""Você é um assistente de IA prestativo.

        Use o seguinte CONTEXTO e HISTÓRICO DA CONVERSA para responder à PERGUNTA DO USUÁRIO.
        Se a informação não estiver no contexto ou no histórico, use seu conhecimento geral.

        --- INÍCIO DO CONTEXTO DA BASE DE CONHECIMENTO ---
        {retrieved_context}
        --- FIM DO CONTEXTO ---

        --- INÍCIO DO HISTÓRICO DA CONVERSA ---
        {conversation_history}
        --- FIM DO HISTÓRICO ---

        PERGUNTA DO USUÁRIO:
        {user_input}

        Sua Resposta:
        """
        return prompt

    def run(self):
        """Inicia o loop principal de interação com o usuário."""
        print("\n--- Agente de IA Ativado ---")
        print("Digite 'sair' a qualquer momento para terminar.")

        while True:
            # 1. Obter entrada do usuário
            user_input = self.input_handler.get_input(mode='text')

            if user_input.lower() == 'sair':
                self.db_manager.close()
                print("--- Agente Desativado ---")
                break

            # 2. Roteamento: Selecionar a API com base na entrada
            selected_api = self.model_router.select_api(user_input)

            # 3. Recuperar histórico e contexto
            conversation_history = self.db_manager.get_history()
            retrieved_context = self.knowledge_base.retrieve_context(user_input)

            # 4. Construir o prompt final
            final_prompt = self._build_prompt(user_input, conversation_history, retrieved_context)

            # 5. Gerar a resposta usando a API selecionada
            agent_response = selected_api.generate_response(final_prompt)

            # 6. Salvar a interação no banco de dados
            self.db_manager.save_interaction(user_input, agent_response)

            # 7. Apresentar a resposta ao usuário
            self.output_handler.display_text(agent_response)