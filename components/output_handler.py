class OutputHandler:
    """Gerencia a saída do agente, seja por texto ou por áudio."""

    def display_text(self, text: str):
        """Exibe a resposta em formato de texto."""
        print(f"\nAgente: {text}\n")

    def speak_audio(self, text: str):
        """
        Converte o texto em áudio e o reproduz.
        Placeholder: requer a biblioteca pyttsx3.
        """
        # Exemplo de implementação com a biblioteca pyttsx3
        # import pyttsx3
        # engine = pyttsx3.init()
        # engine.say(text)
        # engine.runAndWait()

        print("AVISO: Saída de áudio não implementada.")
        self.display_text(f"(Resposta em áudio): {text}")