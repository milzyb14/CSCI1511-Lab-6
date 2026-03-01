# User Login System
# Myles Buchanan 
# Create a program that simulates a user login system 
#   using a dictionary to store usernames and passwords.
# 02-27-2026

users = {

    'myles': {
        'username' : 'milzyb14',
        'password' : 'myrealpassword'
    },

    'kyle': {
        'username' : 'kyledaboss',
        'password' : 'kylepassword'
    },

    'mike': {
        'username' : 'mikepen',
        'password' : 'mikepen453'
    },

    'barack': {
        'username' : 'Barack Obama',
        'password' : 'bigprezzz'
    },

    'temp': {
        'username' : 'TempUser',
        'password' : 'Guest'
    }
}


for user in users.items():
    print("Please enter your username: ")
    username = input()
    if username not in users:
        print("Error: Username not found.")
    else:       
        print("Please enter your password: ")
        password = input()


    
  