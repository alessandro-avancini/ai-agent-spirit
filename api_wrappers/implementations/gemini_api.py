import google.generativeai as genai
from api_wrappers.base_api import IApiWrapper
from config import GEMINI_API_KEY

class GeminiApi(IApiWrapper):
    """Implementação do wrapper para a API Google Gemini."""
    def __init__(self):
        try:
            genai.configure(api_key=GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-pro')
        except Exception as e:
            raise ValueError(f"Erro ao configurar a API do Gemini: {e}")

    def generate_response(self, prompt: str) -> str:
        print("--- Usando API do Gemini ---")
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Erro ao gerar resposta com Gemini: {e}"