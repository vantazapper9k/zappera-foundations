def find_task(tasks:list[dict], task_id: int) -> dict | None:
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


def add_task(tasks:list[dict], task_id: int) -> bool:
    if type(task_id) is not int or task_id <= 0:
        return False

    if find_task(tasks, task_id) is not None:
        return False

    tasks.append({
        "id": task_id,
        "status": "queued"
    })

    return True