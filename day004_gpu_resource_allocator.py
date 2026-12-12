gpus = [
    {"id": 901, "status": "available", "memory": 24},
    {"id": 902, "status": "reserved", "memory": 48},
    {"id": 903, "status": "available", "memory": 8},
    {"id": 904, "status": "disabled", "memory": 80}
]

def validate_request(gpu_id, required_memory):
    if type(gpu_id) is not int or type(required_memory) is not int:
        return False
    elif gpu_id<=0 or required_memory<=0:
        return False
    elif required_memory % 8 != 0:
        return False
    return True


def find_gpu(gpus, gpu_id):
    for gpu in gpus:
        if gpu["id"]==gpu_id:
            return gpu
        return None

def allocate_gpu(gpus, gpu_id, required_memory):
    call=validate_request(gpu_id, required_memory)
    if not call:
        return False
    elif call:
        call2=find_gpu(gpus, gpu_id)
        if not call2:
            return False
        elif call2["status"] != "available":
            return False
        elif call2["memory"]<required_memory:
            return False
        call2["status"]="reserved"
        return True




if __name__ == "__main__":
    import copy

    before = copy.deepcopy(gpus)

    assert validate_request(901, 16) is True
    assert validate_request("901", 16) is False
    assert validate_request(901, 0) is False
    assert validate_request(True, 16) is False

    assert find_gpu(gpus, 901) is gpus[0]
    assert find_gpu(gpus, 999) is None
    assert find_gpu([], 901) is None
    assert gpus == before

    assert allocate_gpu(gpus, 999, 16) is False
    assert allocate_gpu(gpus, 902, 16) is False
    assert allocate_gpu(gpus, 903, 16) is False
    assert allocate_gpu(gpus, 904, 16) is False
    assert allocate_gpu(gpus, 901, -1) is False
    assert allocate_gpu([], 901, 16) is False

    assert gpus == before

    assert allocate_gpu(gpus, 901, 16) is True
    assert gpus[0]["status"] == "reserved"
    assert gpus[0]["memory"] == 24
    assert gpus[1:] == before[1:]

    assert allocate_gpu(gpus, 901, 16) is False

    print("DAY 008: 20 checks passed")

    new_gpus = [
        {"id": 951, "status": "available", "memory": 16},
        {"id": 952, "status": "available", "memory": 32}
    ]
    assert allocate_gpu(new_gpus, 951, 17) is False
    assert allocate_gpu(new_gpus, 951, 16) is True
    assert new_gpus[1]["status"]=="available"