from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime
from config import DATABASE_URL

Base = declarative_base()

class ConversationHistory(Base):
    """Modelo da tabela para armazenar o histórico de conversas."""
    __tablename__ = "conversation_history"

    id = Column(Integer, primary_key=True, index=True)
    user_message = Column(String, nullable=False)
    agent_response = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Interaction(user='{self.user_message[:20]}', agent='{self.agent_response[:20]}')>"

# Cria o banco de dados e a tabela se não existirem
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)