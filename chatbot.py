"""Chatbot Engine Class."""
from responses import KNOWLEDGE_BASE, get_calculator
from utils import type_print, format_msg
from colorama import Fore
import datetime

class Chatbot:
    def __init__(self, name):
        self.user_name = name
        self.start_time = datetime.datetime.now()
        self.counter = 0

    def process_input(self, user_input):
        self.counter += 1
        query = user_input.lower().strip()
        
        if any(op in query for op in ['+', '-', '*', '/']):
            return get_calculator(query)
        
        response = KNOWLEDGE_BASE.get(query)
        if callable(response):
            return response()
        return response or "I'm not sure how to respond to that. Try asking for a 'joke' or 'time'!"

    def log_history(self, user_in, bot_out):
        with open("chat_history.txt", "a") as f:
            f.write(f"[{datetime.datetime.now()}] User: {user_in} | Bot: {bot_out}\n")