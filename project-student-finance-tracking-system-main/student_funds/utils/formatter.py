from colorama import Fore, Style, init
init(autoreset=True)

def format_transaction(t):
    type_color = Fore.GREEN if t.type == "income" else Fore.RED
    return f"{t.id:3} | {t.date.strftime('%Y-%m-%d')} | {t.category:15} | {type_color}{t.type:7}{Style.RESET_ALL} | ${t.amount:8.2f} | {t.description}"
