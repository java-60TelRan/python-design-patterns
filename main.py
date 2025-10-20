import copy
protoUser = {"role": "USER", "features": ["read"]}
protoAdmin = {"role": "ADMIN", "features":["read", "write"]}
user1 = copy.deepcopy(protoUser)
user1["name"] = "Vasya"
admin1 = copy.deepcopy(protoAdmin)
admin1["name"] = "Olya"
print(user1)
print(admin1)