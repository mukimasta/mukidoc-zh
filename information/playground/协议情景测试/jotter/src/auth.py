users = {}  # key: email

def register(email, password):
    if email in users:
        raise ValueError("exists")
    users[email] = {"email": email, "password": password}
