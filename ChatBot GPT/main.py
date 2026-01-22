from backend import ChatBot
import sys
from PyQt6.QtWidgets import (QMainWindow, QLineEdit,
                             QPushButton, QTextEdit, QApplication)
import threading

class ChatbotWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setMinimumSize(700, 500)
        self.setWindowTitle("Chatbot")
        self.chatbot = ChatBot()

        # Add chat area widget
        self.chat_area = QTextEdit(self)
        self.chat_area.setGeometry(10, 10, 480, 320)
        self.chat_area.setReadOnly(True)

        # Add the input field widget
        self.input_field = QLineEdit(self)
        self.input_field.setGeometry(10, 340, 480, 30)
        self.input_field.returnPressed.connect(self.send_message) # type:ignore

        # Add the send button
        self.button = QPushButton("Send", self)
        self.button.setGeometry(500, 340, 80, 30)
        self.button.clicked.connect(self.send_message) # type:ignore

        self.show()

    def send_message(self):
        user_input = self.input_field.text().strip()
        self.chat_area.append(f"<p style='color: #706f6c'>Me: {user_input} </p>")
        self.input_field.clear()
        thread = threading.Thread(target=self.get_bot_response, args=(user_input,))
        thread.start()

    def get_bot_response(self, user_input):
        response = self.chatbot.get_response(user_input)
        self.chat_area.append(f"<p style='color: #706f6c; background-color: #E9E9E9'>Bot: {response}</p>")




app = QApplication(sys.argv)
window = ChatbotWindow()
sys.exit(app.exec())