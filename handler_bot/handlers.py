from .messages import ADDED, UPDATED, NOT_FOUND, EMPTY

def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    if len(args) != 2:
        return "Expected format: add <name> <phone>"
    name, phone = args
    contacts[name] = phone
    return ADDED

def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    if len(args) != 2:
        return "Expected format: change <name> <new_phone>"
    name, new_phone = args
    if name in contacts:
        contacts[name] = new_phone
        return UPDATED
    return NOT_FOUND

def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    if len(args) != 1:
        return "Expected format: phone <name>"
    name = args[0]
    return contacts.get(name, NOT_FOUND)

def show_all(args: list[str], contacts: dict[str, str]) -> str:
    if args:
        return "Expected format: all"
    if not contacts:
        return EMPTY
    return "\n".join(f"{n}: {p}" for n, p in contacts.items())