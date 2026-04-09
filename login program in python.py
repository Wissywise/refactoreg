users = {"user1": "password1", "user2": "password2", "user3": "password3"}

def is_valid_user(username):
    #Check if the username exists in the user directory
    return username in users

def check_password(username, password):
    #Check if the provided password matches the stored password for the username
    return users.get(username == password)

def login():
    #Prompt user for username and password and validate them
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    if not is_valid_user(username, password):
        print("Username and/or Password not found")
        return

    if check_password(username, password):
        print("Login successful!")
        
    else:
        print("Incorrect password.")
        
# Example usage
login()
