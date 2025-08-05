class InputHandler:
    """Gerencia a entrada do usuário, seja por texto ou por voz."""

    def get_input(self, mode: str = 'text') -> str:
        """
        Captura a entrada do usuário.

        Args:
            mode (str): 'text' para entrada de teclado, 'voice' para áudio.

        Returns:
            str: O texto da entrada do usuário.
        """
        if mode == 'voice':
            return self._transcribe_audio()
        else:
            return input("Você: ")

    def _transcribe_audio(self) -> str:
        """
        Captura áudio do microfone e o transcreve para texto.
        Placeholder: requer a biblioteca SpeechRecognition.
        """
        # Exemplo de implementação com a biblioteca SpeechRecognition
        # import speech_recognition as sr
        # r = sr.Recognizer()
        # with sr.Microphone() as source:
        #     print("Diga algo...")
        #     audio = r.listen(source)
        # try:
        #     text = r.recognize_google(audio, language='pt-BR')
        #     print(f"Você disse: {text}")
        #     return text
        # except sr.UnknownValueError:
        #     return "Não entendi o que você disse."
        # except sr.RequestError as e:
        #     return f"Erro de serviço; {e}"

        print("AVISO: Entrada de voz não implementada. Use o modo texto.")
        return input("(Placeholder de voz) Você: ")