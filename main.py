import random

playagain = "yes"

while playagain.lower() == "yes":
    
    # list of characters to choose from
    letters = ["A","B","C","D","E","F","G","H","I","J",
               "a","b","c","d","e","f","g","h","i","j",
               "0","1","2","3","4","5","6","7","8","9"]

    password = ""

    # password length = 6
    for i in range(6):
        password += random.choice(letters)

    print("\nYour password is:", password)

    guess = input("Type the password exactly as shown: ")

    if guess == password:
        print("Correct! Well done!")
    else:
        print("Wrong! The correct password was:", password)

    playagain = input("\nDo you want to play again? (yes/no): ")
