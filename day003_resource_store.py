resources=[
    {"id":701, "status":"available"},
    {"id":702, "status":"reserved"},
    {"id":703, "status": "disabled"},
    {"id":704, "status": "available"}
]
def find_resource(resources, resource_id):
    for resource in resources:
        if not resource:
            return False
        if resource_id==resource["id"]:
            return resource
    return None

def change_status(resources, resource_id, new_status):
    search=find_resource(resources, resource_id)
    if search==None:
        return False
    elif search["status"]=="available" and new_status=="reserved":
        search["status"]=new_status
        return True
    elif search["status"]=="reserved" and new_status=="available":
        search["status"]=new_status
        return True
    else:
        return False


def get_status(resources, resource_id):
    search2=find_resource(resources, resource_id)
    if search2 is None:
        return None
    elif search2:
        return search2["status"]


if __name__=="__main__":
    print(change_status(resources, 701, "reserved"))
    print(resources[0])
    print(get_status(resources, 701))
    print(get_status(resources, 703))
    print(get_status(resources, 999))