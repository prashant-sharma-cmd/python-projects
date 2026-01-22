import cohere

class ChatBot:
    def __init__(self):
        self.client = cohere.Client(api_key="XgOjJHZitLaqYTkczMqwH4ANTBehseiKdL3PAdHw")

    def get_response(self, user_input):
        response = self.client.chat(
            model="command-r-plus",
            message= user_input,
            temperature=0.5
        )
        return response.text


if __name__ == '__main__':
    chatbot = ChatBot()
    print(chatbot.get_response("Tell me a long story"))