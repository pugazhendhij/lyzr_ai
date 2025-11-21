import gradio as gr
import os
import google.generativeai as geminiai
import logging
from dotenv import load_dotenv
load_dotenv()

# Configure your API KEY
geminiai.configure(api_key = os.getenv("GOOGLE_API_KEY"))

class ChatConversation:

    def __init__(self):
        self.history = []
        self.model = geminiai.GenerativeModel("gemini-2.0-flash")


    def get_response(self):
        response = self.model.generate_content(self.history)
        logging.info(f"Gemini AI Response {response.text}")
        return response.text
            
    def get_chat_history(self):
        return self.history

    def chatbot(self,message,history):
        """
        1. append the user message into the history
        2. append the assistant message into the history
        """
        self.history = []
        if history:
            for user_msg, assistant_msg in history:
                self.history.append({"role": "user", "parts": [user_msg]})
                self.history.append({"role": "model", "parts": [assistant_msg]})

        self.history.append({"role": "user", "parts": [message]})
        reply = self.get_response()
        self.history.append({"role": "model", "parts": [reply]})
        return reply


bot = ChatConversation()
gr.ChatInterface(fn=bot.chatbot).launch()
