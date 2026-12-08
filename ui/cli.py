def ask_int(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Please enter a number between {minimum} and {maximum}.")


def ask_text(prompt: str) -> str:
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")