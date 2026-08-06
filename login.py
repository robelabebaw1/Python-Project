#Name: Robel Abebaw Adane    ID: CTC-2828-26
import time
Profiles = [{"Username": "Dagim", "Password": "da@123"}, {"Username": "Elsa", "Password": "el@234"}, {"Username": "Alex", "Password": "ale@345"}]

def countdown():
    for i in range(60, 0, -1):      
        print(f"Try again in {i} seconds", end="\r")
        time.sleep(1)
    
attempts = 0                                                                                               
while  True: 
    print("\nWelcome! Please login")
    Username = input("Enter your first name: ")
    Password = input("Enter your password: ")
        
    verified = False
    
    for i in Profiles:
        if i["Username"] == Username and i["Password"] == Password:
            verified = True
            break
    
    if verified:
        print("\nLogin Successfully!")
        break
    
    attempts += 1
    print("Incorrect Username or Password") 
    
    if attempts < 5:
        print(f"Current attempt: {attempts}/5")
    else:
        print("\nToo many failed attempts!")
        countdown()
        print("\n")
        attempts = 0