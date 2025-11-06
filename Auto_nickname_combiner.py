import random
import time
from textwrap import fill

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    # Fallback if colorama isn't installed
    class Dummy:
        def __getattr__(self, _): return ""
    Fore = Style = Dummy()

def combine_names(name1, name2, style=1):
    """Combine two names using different styles"""
    n1, n2 = name1.strip().capitalize(), name2.strip().capitalize()

    if style == 1:
        return n1[:2] + n2[-2:]
    elif style == 2:
        return n1[:len(n1)//2] + n2[len(n2)//2:]
    elif style == 3:
        return ''.join(random.choice(n1 + n2) for _ in range(4))
    elif style == 4:
        return (n1[:3] + n2[:3]).capitalize()
    elif style == 5:
        return (n2[:2] + n1[-2:]).capitalize()
    else:
        return n1[:2] + n2[-2:]


def generate_meaning():
    meanings = [
        "brings joy and energy!", 
        "means 'bright and kind-hearted'.", 
        "represents creativity and adventure!", 
        "symbolizes wisdom and friendship.",
        "sounds like a hero’s name!",
        "is full of mystery and charm."
    ]
    return random.choice(meanings)


def display_styles():
    """Show available nickname styles"""
    print(Fore.CYAN + "\nChoose a nickname style:")
    print("1. First 2 of Name1 + Last 2 of Name2")
    print("2. First half of Name1 + Second half of Name2")
    print("3. Random mix of letters")
    print("4. First 3 letters of both names")
    print("5. Reversed combination\n")

def main():
    nickname_history = []
    print(Fore.MAGENTA + Style.BRIGHT + "\n Auto Nickname Combiner ")
    print(Fore.YELLOW + "Create fun nicknames by mixing two names!\n")

    while True:
        name1 = input(Fore.GREEN + "Enter first name: ").strip()
        name2 = input(Fore.GREEN + "Enter second name: ").strip()

        display_styles()
        try:
            style = int(input(Fore.CYAN + "Enter your style choice (1–5): "))
        except ValueError:
            style = 1

        nickname = combine_names(name1, name2, style)
        time.sleep(0.5)
        print(Fore.LIGHTBLUE_EX + f"\nYour generated nickname: {nickname}")
        print(Fore.LIGHTYELLOW_EX + f"Meaning: {nickname} {generate_meaning()}\n")

        nickname_history.append(nickname)

        again = input(Fore.CYAN + "Generate another nickname? (y/n): ").lower()
        if again != 'y':
            break

    print(Fore.GREEN + "\n--- Nickname History ---")
    for idx, n in enumerate(nickname_history, 1):
        print(f"{idx}. {n}")

    print(Fore.MAGENTA + "\nThanks for using Auto Nickname Combiner!")


if __name__ == "__main__":
    main()
