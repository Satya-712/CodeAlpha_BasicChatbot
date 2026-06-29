"""Application entry point."""
from chatbot import Chatbot
from utils import type_print, format_msg
from colorama import Fore

def main():
    print(format_msg("="*50, Fore.GREEN))
    type_print("WELCOME TO CODEALPHA CHATBOT", color=Fore.GREEN)
    print(format_msg("="*50, Fore.GREEN))
    
    name = input(Fore.YELLOW + "Please enter your name: " + Fore.RESET)
    bot = Chatbot(name)
    type_print(f"Nice to meet you, {name}! Type 'help' to see options or 'bye' to exit.")

    while True:
        user_in = input(Fore.BLUE + f"{name}: " + Fore.RESET)
        if user_in.lower() in ['bye', 'exit', 'quit']:
            type_print("Goodbye! Have a great day.", color=Fore.RED)
            break
        
        if user_in.lower() == 'help':
            print("Commands: joke, time, '10 + 5', hello, how are you...")
            continue
            
        response = bot.process_input(user_in)
        type_print(f"Bot: {response}", color=Fore.MAGENTA)
        bot.log_history(user_in, response)

if __name__ == "__main__":
    main()