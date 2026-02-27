# User Login System
# Myles Buchanan 
# Create a program that simulates a user login system 
#   using a dictionary to store usernames and passwords.
# 02-27-2026

user_0 = {
    'username' : 'milzyb14',
    'password' : 'myrealpassword'
}

user_1 = {
    'username' : 'mckenzie',
    'password' : 'mckenziepassword'
}

user_2 = {
    'username' : 'mikepen',
    'password' : 'mikepen453'
}

user_3 = {
    'username' : 'Barack Obama',
    'password' : 'bigprezzz'
}


user_4 = {
    'username' : 'TempUser',
    'password' : 'Guest'
}

users = [user_0, user_1, user_2, user_3, user_4]

for user in users:
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    if 'username' not in user:
        print("Error: User not found.")
        break
    else: print("Please enter your password: ")
    if password != user['password']:
        print("Error: Incorrect password. You have three remaining attempts.")
        break