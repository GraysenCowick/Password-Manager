#Welcome to your Password Manager!

#Please choose an option:
#1. Add new credentials
#2. View credentials
#3. Delete credentials
#4. Quit

#Enter choice: 


print("Welcome to your password manager!")

credintials = {}

running = True
while running:
    print("Please choose an option")
    print("1. Add new credintials")
    print("2. View credintials")
    print("3. Delete credintials")
    print("4. Quit")

    user_choice = int(input("Please enter a number here: "))

    if user_choice == 1:
        site = input("Website: ")
        username = input("Username: ")
        password = input ("Password: ")
        credintials[site] = (username, password)
        
    elif user_choice == 2:
        site = input("What site would you like to view? ")
        if site in credintials:
            print(credintials[site][0])
            print(credintials[site][1])
        else:
            print("No credintials found for that site.")
    elif user_choice == 3:
        site = input("Please enter what site you would like to delete: ")
        if site in credintials:
            del credintials[site]
        else:
            print("Site not found.")
    elif user_choice == 4:
        break
    else:
        print("Invalid input, please try again")