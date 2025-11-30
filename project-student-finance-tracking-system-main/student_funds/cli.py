from colorama import init, Fore
from student_funds.services.transaction_service import create_transaction, get_all_transactions
from student_funds.models.transaction import Transaction
from student_funds.utils.input_utils import get_float, get_non_empty_string

# Initialize Colorama
init(autoreset=True)

def run_menu():
    while True:
        print(Fore.CYAN + "\n=== Student Fund Tracker Menu ===")
        print(Fore.YELLOW + "1. Add Income")
        print(Fore.YELLOW + "2. Add Expense")
        print(Fore.YELLOW + "3. View Transactions")
        print(Fore.YELLOW + "4. View Balance")
        print(Fore.YELLOW + "5. Exit")

        choice = input(Fore.GREEN + "Enter your choice: ").strip()

        if choice == "1":
            amount = get_float("Enter income amount: ")
            desc = get_non_empty_string("Enter description: ")

            create_transaction(type_="income",
                amount=amount,
                description=desc)
            print(Fore.GREEN + f"✅ Income added: {amount} - {desc}")

        elif choice == "2":
            amount = get_float("Enter expense amount: ")
            desc = get_non_empty_string("Enter description: ")
            add_transaction(Transaction(amount, "expense", desc))
            print(Fore.RED + f"❌ Expense recorded: {amount} - {desc}")

        elif choice == "3":
            transactions = get_all_transactions()
            if not transactions:
                print(Fore.YELLOW + "No transactions found.")
                continue

            print(Fore.CYAN + f"{'Date':<20} {'Type':<10} {'Amount':<10} Description")
            print(Fore.CYAN + "-"*60)
            for t in transactions:
                color = Fore.GREEN if t.type == 'income' else Fore.RED
                print(
                    color +
                    f"{t.created_at.strftime('%Y-%m-%d %H:%M'):<20} "  # format datetime nicely
                    f"{t.type:<10} "
                    f"{t.amount:<10} "
                    f"{t.description} "
                )

        elif choice == "4":
            balance = 0
            color = Fore.GREEN if balance >= 0 else Fore.RED
            print(color + f"💰 Current Balance: {balance}")

        elif choice == "5":
            print(Fore.CYAN + "Goodbye!")
            break

        else:
            print(Fore.RED + "Invalid choice. Please enter a number between 1 and 5.")
