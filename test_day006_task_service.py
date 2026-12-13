from day006_task_service import (
    get_status,
    count_tasks,
    register_task
)


def test_get_status():
    tasks = [
        {"id": 701, "status": "queued"}
    ]

    assert get_status(tasks, 701) == "queued"


def test_missing_task():
    tasks = []

    assert get_status(tasks, 999) is None


def test_count_tasks():
    tasks = [
        {"id": 701, "status": "queued"},
        {"id": 702, "status": "queued"},
        {"id": 703, "status": "running"}
    ]

    assert count_tasks(tasks, "queued") == 2

def test_register_task():
    tasks=[
        {"id": 701, "status": "queued"}
    ]
    result=register_task(tasks, 702)
    assert result=="Task registered"
    assert len(tasks)==2
    assert get_status(tasks, 702)=="queued"

def test_duplicate_task():
    tasks=[
        {"id": 701, "status": "queued"}
    ]
    result=register_task(tasks, 701)
    assert result == "Registration rejected"
    assert len(tasks)==1

def test_invalid_task():
    tasks=[
        {"id":701, "status":"queued"}
    ]
    result=register_task(tasks, -5)
    assert result=="Registration rejected"
    assert tasks==[{"id":701, "status":"queued"}]