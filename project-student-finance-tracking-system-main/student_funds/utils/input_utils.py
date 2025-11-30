def get_float(prompt: str) -> float:
    """
    Prompt the user to enter a float value.
    Keeps asking until a valid float is entered.
    """
    while True:
        try:
            value = input(prompt).strip()
            value_float = float(value)
            return value_float
        except ValueError:
            print("❌ Invalid number. Please enter a valid numeric value.")


def get_non_empty_string(prompt: str) -> str:
    """
    Prompt the user to enter a non-empty string.
    Keeps asking until a non-empty string is entered.
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("❌ Input cannot be empty. Please enter a valid value.")
