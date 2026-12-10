def parse_command(raw):
    cleaned=raw.strip()
    parts=cleaned.split()
    if parts==[]:
        return (None, None, "empty input")
    command=parts[0]
    if command not in ("reserve", "release", "status", "quit"):
        return (None, None, "unsupported command")
    if command=="quit":
        if len(parts) != 1:
            return (None, None, "invalid format")
        return (command, None, None)
    if len(parts) != 2:
        return (None, None, "invalid format")
    try:
        resource_id=int(parts[1])
    except ValueError:
        return (None, None, "Invalid ID")
    if resource_id<=0:
        return (None, None, "Invalid ID")
    return (command, resource_id, None)

if __name__ == "__main__":
    print(parse_command("reserve 701"))
    print(parse_command("reserve"))
    print(parse_command("reserve abc"))
    print(parse_command("reserve 0"))
    print(parse_command("quit"))
    print(parse_command("quit 701"))
    print(parse_command(""))
    print(parse_command("delete 701"))