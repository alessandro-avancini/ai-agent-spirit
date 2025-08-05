from transformers import pipeline
from config import SUBJECT_LABELS, API_ROUTE_MAPPING
from api_wrappers.base_api import IApiWrapper
from api_wrappers.implementations.gemini_api import GeminiApi
# from api_wrappers.implementations.openai_api import OpenAIApi
from api_wrappers.implementations.local_llm_api import LocalLLMApi


class ModelRouter:
    """
    Usa um modelo de IA para classificar a intenção do usuário e, em seguida,
    usa um mapeamento definido para selecionar a API apropriada.
    """

    def __init__(self):
        print("Carregando o modelo classificador de IA para roteamento...")
        try:
            self.classifier = pipeline(
                "zero-shot-classification",
                model="facebook/bart-large-mnli"
            )
            print("Modelo classificador carregado com sucesso.")
        except Exception as e:
            print(f"ERRO: Falha ao carregar o modelo classificador. {e}")
            self.classifier = None

        self.api_class_map = {
            "GeminiApi": GeminiApi,
            # "OpenAIApi": OpenAIApi,
            "LocalLLMApi": LocalLLMApi,
        }

    def select_api(self, user_prompt: str) -> IApiWrapper:
        """
        Seleciona e instancia a classe de API apropriada.

        Returns:
            IApiWrapper: Uma instância da classe de API selecionada.
        """
        if not self.classifier:
            print("AVISO: Classificador não disponível. Usando API local como fallback.")
            return self.api_class_map["LocalLLMApi"]()

        print(f"Roteando prompt: '{user_prompt[:50]}...'")

        # Etapa 1: IA classifica o prompt
        result = self.classifier(user_prompt, SUBJECT_LABELS)
        best_subject = result['labels'][0]
        score = result['scores'][0]
        print(f"Assunto detectado: '{best_subject}' (Confiança: {score:.2f})")

        # Etapa 2: Mapeamento para selecionar a classe da API
        api_class_name = API_ROUTE_MAPPING.get(best_subject)

        if not api_class_name:
            print(f"AVISO: Assunto '{best_subject}' não mapeado. Usando API local.")
            ApiClass = self.api_class_map["LocalLLMApi"]
        else:
            ApiClass = self.api_class_map.get(api_class_name)
            if not ApiClass:
                print(f"ERRO: Classe de API '{api_class_name}' não encontrada. Usando API local.")
                ApiClass = self.api_class_map["LocalLLMApi"]

        return ApiClass()