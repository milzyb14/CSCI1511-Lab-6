# User Login System
# Myles Buchanan 
# Create a program that simulates a user login system 
#   using a dictionary to store usernames and passwords.
# 02-27-2026

users = {
   'guest': 'guest',
   'gwalters' : 'S3curePass!',
   'admin' : 'Admin@2024',
   'jsmith' : 'MyPass99',
   }

print('\nWelcome to the User Login System!')
username = input('\nEnter username: ')

if username not in users: 
    print('\nUser not found. Exiting.')
else:
    # Allows user to enter password up to 3 times.
    attempts = 0
    while attempts < 3:
        password = input('Enter password: ')
        # Checks if the entered password matches the stored password for the username.
        if password == users[username]:
            if username == 'guest':
                security_level = 'Guest access'
            else: 
                security_level = 'Security Level 1'

            print (f'\nWelcome, {username}! You have {security_level}.')
            break
        else:
            attempts += 1
            if attempts == 3:
                print('Too many failed attempts. Access denied.')
            else:
                print('Access Denied.')
                # Exits the program after 3 failed attempts.
                exit() 