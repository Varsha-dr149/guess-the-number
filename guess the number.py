##import random
##computer_number=random.randint(1,10)
##for i in range(6):
##    user_guess=int(input())
##    
##    if(computer_number>user_guess):
##        print("Number is Low")
##    elif(computer_number<user_guess):
##        print("Number is High")
##    else:
##        print("congrats!,guess the number")
##if(user_guess!=computer_number):
##    print("The Number",computer_number)

##def collatz(number):
##    if number%2==0:
##        number=number/2
##    else:
##        number=number*3+1
##    print(number)
##    return(number)
##while True:
##    try:
##        user_input=int(input("Enter the number"))
##        break
##    except:
##        print("Enter the valid input")
##while user_input!=1:
##    user_input=collatz(user_input)
##
