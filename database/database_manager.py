from database.models import SessionLocal, ConversationHistory


class DatabaseManager:
    """Gerencia as sessões e operações com o banco de dados de conversas."""

    def __init__(self):
        self.db_session = SessionLocal()

    def save_interaction(self, user_msg: str, agent_msg: str):
        """Salva uma nova interação no banco de dados."""
        new_interaction = ConversationHistory(
            user_message=user_msg,
            agent_response=agent_msg
        )
        self.db_session.add(new_interaction)
        self.db_session.commit()
        print("Interação salva no banco de dados.")

    def get_history(self, limit: int = 5) -> str:
        """
        Recupera as últimas interações do banco de dados e as formata como uma string.
        """
        interactions = self.db_session.query(ConversationHistory).order_by(
            ConversationHistory.timestamp.desc()
        ).limit(limit).all()

        if not interactions:
            return "Nenhum histórico de conversa encontrado."

        # Inverte a lista para ter a ordem cronológica correta
        history_str = "\n".join(
            [f"Usuário: {i.user_message}\nAgente: {i.agent_response}" for i in reversed(interactions)]
        )
        print("Histórico de conversa recuperado.")
        return history_str

    def close(self):
        self.db_session.close()