doll_two = {
    "size": 12, 
    "inner_doll": {
        "size": 7, 
        "inner_doll": None
    }
}
# Expected output: 7

def open_doll(doll):
    inner = doll.get("inner_doll")
    if inner is None:
        return doll.get("size")
    return open_doll(inner)
print(open_doll(doll_two))
