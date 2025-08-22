'''
1 for snake
-1 for water 
0 for gun

'''
import random

computer = random.choice([-1,0,1])
you_input = input("Enter your move (snake, water or gun): ")

you_dict = { "snake" : 1,
             "water" : -1,
             "gun" : 0}


reverse_dict = { 1 : "snake",
                 -1 : "water",
                 0 : "gun"}

you = you_dict[you_input]

print(f"You chose {reverse_dict[you]}\nComputer chose {reverse_dict[computer]} ")

if(computer == you):
    print("It's a draw")

else:
    if(computer == -1 and you == 1) :
        print("You win!")

    elif(computer == -1 and you == 0) :
        print("You lose!")

    elif(computer == 1 and you == -1):
        print("You lose!")

    elif(computer == 1 and you == 0):
        print("You win!")

    elif(computer == 0 and you == 1):
        print("You lose!")

    elif(computer == 0 and you == -1):
        print("You win!")

    else:
        print("Something went wrong")



