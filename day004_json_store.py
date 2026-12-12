import os
import json
data=[
    {"id": 901, "status": "reserved"}
]
with open("day004_example.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)

with open("day004_example.json","r", encoding="utf-8")as file:
    restored=json.load(file)
#print(restored)
#print(type(restored))

def load_resources(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            selected=json.load(file)
            if not isinstance(selected, list):
                raise ValueError("JSON data must be a list")
            return selected
    except FileNotFoundError:
        return []

def save_resources(path, resources):
    if not isinstance(resources, list):
        raise ValueError("resources must be a list")
    load_resources(path)
    temporary_path = path + ".tmp"
    with open(temporary_path, "w", encoding="utf-8")as file:
        json.dump(resources, file, indent=2)
    os.replace(temporary_path, path)
    return True



