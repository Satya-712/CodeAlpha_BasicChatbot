"""Knowledge base for the chatbot."""
import random
import datetime

def get_calculator(query):
    """Handles basic arithmetic."""
    try:
        parts = query.split()
        op = next((p for p in parts if p in ['+', '-', '*', '/']), None)
        a, b = float(parts[0]), float(parts[2])
        if op == '+': return f"Result: {a + b}"
        if op == '-': return f"Result: {a - b}"
        if op == '*': return f"Result: {a * b}"
        if op == '/': return f"Result: {a / b}"
    except:
        return "Sorry, I couldn't calculate that. Use format: '10 + 5'"

KNOWLEDGE_BASE = {
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! What's on your mind?",
    "good morning": "Good morning! Hope you have a productive day.",
    "how are you": "I'm functioning at peak efficiency! How about you?",
    "what is your name": "I am CodeAlpha Bot v1.0.",
    "who created you": "I was developed by a passionate developer during their CodeAlpha internship.",
    "what can you do": "I can chat, solve math, tell jokes, and provide the date/time!",
    "thank you": "You're very welcome!",
    "joke": lambda: random.choice(["Why do programmers prefer dark mode? Because light attracts bugs!", "Why was the computer cold? It left its Windows open."]),
    "time": lambda: f"Current date and time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
}