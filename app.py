def welcome():
    return "Welcome to Task Manager!"

print(welcome())

def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful!"
    else:
        return "Invalid credentials"
