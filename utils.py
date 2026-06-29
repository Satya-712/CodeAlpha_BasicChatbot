"""Utility functions for UI and typing effects."""
import time
import sys
from colorama import Fore, Style, init

init(autoreset=True)

def type_print(text, delay=0.02, color=Fore.WHITE):
    """Prints text with a typewriter animation."""
    sys.stdout.write(color + Style.BRIGHT)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print(Style.RESET_ALL)

def format_msg(msg, color=Fore.CYAN):
    """Returns formatted string for console."""
    return color + Style.BRIGHT + msg + Style.RESET_ALL