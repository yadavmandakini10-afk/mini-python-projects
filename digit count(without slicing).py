
user_input = int(input("enter a digit to find length:"))


count=0
while user_input>0:
    last_digit=user_input%10
    count+=1
    user_input = user_input//10
print("The count of digits in given input is", count)