from day002_command_parser import parse_command

from day001_state_engine_v2 import (
    find_task,
    transition_task,
    get_task_status
)

tasks = [
    {"id": 601, "status": "queued"},
    {"id": 602, "status": "running"},
    {"id": 603, "status": "completed"},
    {"id": 604, "status": "failed"},
    {"id": 605, "status": "queued"}
]
def execute_command(tasks, raw):
    command, task_id, error=parse_command(raw)
    if error is not None:
        return "ERROR:" +error
    if command=="quit":
        return "Goodbye"
    if command=="start":
        ok=transition_task(tasks, task_id, "running")
        if ok:
            return f"OK: {task_id} -> running"
        else:
            return "ERROR: transition rejected"
    if command=="complete":
        ok=transition_task(tasks, task_id, "completed")
        if ok:
            return f"OK: {task_id} -> completed"
        else:
            return "ERROR: transition rejected"
    if command=="status":
        status=get_task_status(tasks, task_id)
        if status is not None:
            return status
        else:
            return "ERROR: task not found"        

def run_cli(tasks):
    print("ZAPPERA TasK CLI")
    while True:
        raw=input(">")
        call=execute_command(tasks, raw)
        print(call)
        if call=="Goodbye":
            break
if __name__ == "__main__":
    run_cli(tasks)

import copy

from day002_task_cli import execute_command


def test_command_flow():
    tasks = [
        {"id": 601, "status": "queued"},
        {"id": 602, "status": "running"},
        {"id": 603, "status": "completed"},
        {"id": 604, "status": "failed"},
        {"id": 605, "status": "queued"}
    ]

    assert execute_command(tasks, "status 601") == "queued"
    assert execute_command(tasks, "start 601") == "OK: 601 -> running"
    assert execute_command(tasks, "status 601") == "running"
    assert execute_command(tasks, "complete 601") == "OK: 601 -> completed"
    assert execute_command(tasks, "status 601") == "completed"

    assert execute_command(tasks, "start 601") == "ERROR: transition rejected"

    assert execute_command(tasks, "complete 602") == "OK: 602 -> completed"


def test_invalid_commands():
    tasks = [{"id": 601, "status": "queued"}]
    before = copy.deepcopy(tasks)

    assert execute_command(tasks, "") == "ERROR: empty input"
    assert execute_command(tasks, "start abc") == "ERROR: invalid ID"
    assert execute_command(tasks, "start -1") == "ERROR: invalid ID"
    assert execute_command(tasks, "delete 601") == "ERROR: unsupported command"
    assert execute_command(tasks, "start") == "ERROR: invalid format"
    assert execute_command(tasks, "start 999") == "ERROR: transition rejected"
    assert execute_command(tasks, "status 999") == "ERROR: task not found"
    assert execute_command(tasks, "complete 601") == "ERROR: transition rejected"
    assert execute_command(tasks, "quit 601") == "ERROR: invalid format"

    assert tasks == before


def test_empty_store():
    assert execute_command([], "start 601") == "ERROR: transition rejected"
    assert execute_command([], "status 601") == "ERROR: task not found"
    assert execute_command([], "quit") == "Goodbye"


