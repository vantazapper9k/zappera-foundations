from day003_resource_parser import parse_command

from day003_resource_store import (
    change_status,
    get_status
)

resources = [
    {"id": 701, "status": "available"},
    {"id": 702, "status": "reserved"},
    {"id": 703, "status": "disabled"},
    {"id": 704, "status": "available"}
]

def execute_command(resources, raw):
    command, resource_id, error=parse_command(raw)
    if error:
        return f"ERROR: {error}"
    if command=="reserve":
        call=change_status(resources, resource_id, "reserved")
        if call:
            return f"OK: {resource_id} -> reserved"
        else:
            return "ERROR: transition rejected"
    elif command=="release":
        call=change_status(resources, resource_id, "available")
        if call:
            return f"OK: {resource_id} -> available"
        else:
            return "ERROR: transition rejected"
    elif command=="status":
        call2=get_status(resources, resource_id)
        if call2 is None:
            return "ERROR: resource not found"
        else:
            return call2
    elif command=="quit":
        return "Goodbye"

def run_cli(resources):
    print("ZAPPERA RESOURCE CLI")
    while True:
        raw=input(">")
        call3=execute_command(resources, raw)
        print(call3)
        if call3=="Goodbye":
            break


if __name__ == "__main__":
    run_cli(resources)

        