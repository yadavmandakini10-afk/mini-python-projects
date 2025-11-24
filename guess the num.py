import random
secret_number = random.randint(1,10)
attempt = 0
while True:
    user_guess = int(input("enter number from (1,10) : "))
    attempt+=1
    if attempt>=10:
        print(f"sorry you run out of attempts:( \nThe secret number was {secret_number}")
        break
    if secret_number != user_guess  :
        if secret_number<user_guess:
            print(f"ummhh !!! NOT A CORRECT GUESS:(   may be too high \n{10-attempt} attempt left ")
            continue
        else:
            print(f"ummhh !!! NOT A CORRECT GUESS:(   may be too low \n{10-attempt} attempt left")
            continue

    else:
        print(f"wow!! you guessed it correct :) \n The secret number nd your chosen number was {secret_number}")
        break
