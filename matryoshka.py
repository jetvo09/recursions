doll_two = {
    "size": 12, 
    "inner_doll": {
        "size": 7, 
        "inner_doll": None
    }
}
# Expected output: 7

def open_doll(doll_two):
    if "inner_doll" in doll_two == None:
        return doll_two.get("size")
    elif int("size") in "inner_doll" > int("size") in doll_two:
        return open_doll(doll_two)
print(open_doll(doll_two))