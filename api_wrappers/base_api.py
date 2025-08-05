from abc import ABC, abstractmethod

class IApiWrapper(ABC):
    """
    Interface (Classe Base Abstrata) que define o contrato para todos os wrappers de API.
    Garante que qualquer implementação de API terá o método `generate_response`.
    """
    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """
        Gera uma resposta com base no prompt fornecido.

        Args:
            prompt (str): O prompt completo a ser enviado para o modelo.

        Returns:
            str: A resposta gerada pelo modelo.
        """
        pass