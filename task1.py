def create_user(name, age, role):
    return {
        "name": name.title(),
        "age": age,
        "role": role
    }

# Store users
users = []
users.append(create_user("alice", 25, "developer"))
users.append(create_user("bob", 30, "manager"))

# Print all users
print("User List:")
for user in users:
    print(user)