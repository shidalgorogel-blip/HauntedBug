#Beware ! this login script is haunted by three creepy bugs

#preseistent credentials store simulated 
credentials = {
    "ghost": "boo123",
    "witch": "Spellbound",
    "zombie": "brains!"
}

def haunted_login(username, password):
    if username in credentials:
        if credentials[username] == password:
            print(f"Welcome back from the grave, ",  {username})
        else:
            print("Incorrect password. Try again.... if you dare.")

    else:
        print("User not found. Summoning new account...")

haunted_login("ghost", "boo123")
haunted_login("vampire", "fangs!")
haunted_login("witch", "Spellbound")   

