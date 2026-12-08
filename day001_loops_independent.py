workers = [
    {"id": 801, "state": "idle"},
    {"id": 802, "state": "busy"},
    {"id": 803, "state": "offline"},
    {"id": 804, "state": "idle"},
    {"id": 805, "state": "busy"}
]
def get_available_workers(workers):
    available=[]
    for worker in workers:
        if worker["state"]=="idle":
            available.append(worker["id"])
    return available
def count_unavailable_workers(workers):
    count=0
    for worker in workers:
        if worker["state"] != "idle":
            count +=1
    return count
def locate_worker(workers, worker_id):
    index=0
    while index < len(workers):
        if workers[index]["id"]==worker_id:
            return index
        index +=1
    return None

assert get_available_workers(workers) == [801, 804]
assert get_available_workers([]) == []

assert count_unavailable_workers(workers) == 3
assert count_unavailable_workers([]) == 0

assert locate_worker(workers, 801) == 0
assert locate_worker(workers, 805) == 4
assert locate_worker(workers, 999) is None
assert locate_worker([], 801) is None