def parse_input(text):
    parts = text.split()
    if len(parts) == 2:
        return parts[0], parts[1]
    return None
