from .parser import parse_input
from .handlers import add_contact, change_contact, show_phone, show_all
from .messages import WELCOME, PROMPT, GOODBYE, HELP, INVALID

def main() -> None:
    contacts: dict[str, str] = {}   # ← lives only inside main()

    print(WELCOME)
    while True:
        try:
            user_input = input(PROMPT)
        except (EOFError, KeyboardInterrupt):
            print("\n" + GOODBYE)
            break

        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print(GOODBYE)
            break
        elif command == "hello":
            print(HELP)
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(args, contacts))
        else:
            print(INVALID)