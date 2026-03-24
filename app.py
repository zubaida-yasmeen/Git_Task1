def welcome():
    return "Welcome to Task Manager!"

print(welcome())

def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful!"
    else:
        return "Invalid credentials"
tasks = []

def add_task(task):
    tasks.append(task)
    return f"Task '{task}' added!"
def notify(message):
    return f"Notification: {message}"
