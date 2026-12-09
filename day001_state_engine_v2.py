tasks = [
    {"id": 601, "status": "queued"},
    {"id": 602, "status": "running"},
    {"id": 603, "status": "completed"},
    {"id": 604, "status": "failed"},
    {"id": 605, "status": "queued"}
]
def find_task(tasks, task_id):
    for task in tasks:
        if task_id ==task["id"]:
            return task
    return None
def transition_task(tasks, task_id, new_status):
    task=find_task(tasks, task_id)
    if task is None:
        return False
    elif task["status"]=="queued" and new_status=="running":
        task["status"]=new_status
        return True
    elif task["status"]=="running" and new_status=="completed":
        task["status"]=new_status
        return True
    return False
def get_task_status(tasks, task_id):
    task=find_task(tasks, task_id)
    if task is None:
        return None
    return task["status"]

if __name__=="__main":
    import copy

    before = copy.deepcopy(tasks)

    assert transition_task(tasks, 605, "completed") is False
    assert transition_task(tasks, 603, "running") is False
    assert transition_task(tasks, 604, "running") is False
    assert transition_task(tasks, 605, "unknown") is False
    assert transition_task(tasks, 999, "running") is False
    assert transition_task([], 601, "running") is False

    assert tasks == before

    assert transition_task(tasks, 601, "running") is True
    assert transition_task(tasks, 602, "completed") is True

    expected = copy.deepcopy(before)
    expected[0]["status"] = "running"
    expected[1]["status"] = "completed"

    assert tasks == expected

    assert get_task_status(tasks, 601) == "running"
    assert get_task_status(tasks, 602) == "completed"

    print("State Engine v2 tests passed")