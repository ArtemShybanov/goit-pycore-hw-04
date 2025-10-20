def parse_input(user_input: str) -> tuple[str, list[str]]:
    parts = user_input.strip().split()
    cmd, *args = parts
    return cmd.lower(), args