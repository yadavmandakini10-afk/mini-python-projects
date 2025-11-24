even_num=[]
odd_num=[]
sum=0
while True:
    input_num=int(input("hello user, type num till which uh wish to find sum:"))
    print(f"Hello user, Type \"even\" to print evn number till {input_num} and Type 'odd' to print sum of odd numbers" )
    usr_inpt=input()
    for i in range(input_num):
        if i%2 == 0:
            even_num.append(i)
        else:
            odd_num.append(i)
    if usr_inpt == "even":
        for evn_sum in (even_num):
            sum=sum+evn_sum
        print(f"The sum of even num till {input_num} is {sum}")
        break
    elif usr_inpt == "odd":
        for odd_sum in (odd_num):
            sum=sum+odd_sum 
        print(f"The sum of odd num till {input_num} is {sum}")
        break
    if usr_inpt != "even" or "odd":
        print("please enter valid input")
        continue
