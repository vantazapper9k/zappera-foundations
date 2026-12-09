def parse_command(raw):
    cleaned=raw.strip()
    if cleaned=="":
        return (None, None, "empty input")
    parts=cleaned.split()
    command=parts[0]
    if command not in ("start","complete", "status", "quit"):
        return (None, None, "unsupported command")
    if command=="quit":
        if len(parts) != 1:
            return (None, None, "invalid format")
        return ("quit", None, None)
    if len(parts) != 2:
        return (None, None, "invalid format")
    try:
        task_id=int(parts[1])
    except ValueError:
        return (None, None, "invalid ID")
    if task_id<=0:
        return (None, None, "invalid ID")
    return (command, task_id, None)
assert parse_command("start 601") == ("start", 601, None)
assert parse_command("complete 602") == ("complete", 602, None)
assert parse_command("status 603") == ("status", 603, None)
assert parse_command("   start   601   ") == ("start", 601, None)
assert parse_command("quit") == ("quit", None, None)

assert parse_command("") == (None, None, "empty input")
assert parse_command("   ") == (None, None, "empty input")
assert parse_command("start abc") == (None, None, "invalid ID")
assert parse_command("start 0") == (None, None, "invalid ID")
assert parse_command("start -1") == (None, None, "invalid ID")
assert parse_command("delete 601") == (None, None, "unsupported command")
assert parse_command("start") == (None, None, "invalid format")
assert parse_command("start 601 extra") == (None, None, "invalid format")
assert parse_command("quit 601") == (None, None, "invalid format")

print("14 parser checks passed")

def parse_command2(raw):
    cleaned=raw.strip()
    if cleaned=="":
        return (None, None, "empty input")
    parts=cleaned.split()
    command=parts[0]
    if command not in ("start", "complete", "status", "quit"):
        return (None, None, "unsupported command")
    if command=="quit":
        return ("quit", None, None)
    try:
        task_id=int(parts[1])
    except ValueError:
        return (None, None, "invalid ID")
    return (command, task_id, None)
