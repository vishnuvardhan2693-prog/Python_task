# Write to file
file = open("team_data.txt", "w")

for user in users:
    file.write(f"{user['name']}, {user['age']}, {user['role']}\n")

file.close()

# Read file
file = open("team_data.txt", "r")
content = file.read()
print("\nFile Content:\n", content)

# Check if file is closed
file.close()
print("File closed:", file.closed)