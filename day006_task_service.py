from day006_task_store import find_task, add_task


tasks = [
    {"id": 601, "status": "queued"},
    {"id": 602, "status": "running"},
    {"id": 603, "status": "completed"}
]

def get_status(tasks: list[dict], task_id: int) -> str | None:
    for task in tasks:
        if task_id==task["id"]:
            return task["status"]
    return None

def count_tasks(tasks: list[dict], status: str) -> int:
    count = 0
    for task in tasks:
        if task["status"]==status:
            count+=1
    return count

def register_task(tasks: list[dict], task_id: int) -> str:
    call=add_task(tasks, task_id)
    if call:
        return "Task registered"
    elif not call:
        return "Registration rejected"    

if __name__ == "__main__":
    assert get_status(tasks, 601) == "queued"
    assert get_status(tasks, 602) == "running"
    assert get_status(tasks, 999) is None
    assert get_status([], 601) is None

    assert count_tasks(tasks, "queued") == 1
    assert count_tasks(tasks, "running") == 1
    assert count_tasks(tasks, "failed") == 0
    assert count_tasks([], "queued") == 0

    assert register_task(tasks, 605) == "Task registered"
    assert register_task(tasks, 605) == "Registration rejected"

    assert count_tasks(tasks, "queued") == 2
    assert get_status(tasks, 605) == "queued"

    print("12 service checks passed")