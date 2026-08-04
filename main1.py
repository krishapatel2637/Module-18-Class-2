import random
balls = ["green", "blue", "red", "red", "red", "green"]
choice = input("Enter ball color blue/green/red: ")
pick = random.choice(balls)
print(f"The picked ball color is {pick}.")
n = balls.count(choice)
total = len(balls)
prob = n/total
if(choice==pick):
    print(f"The probabilty of {pick} ball is {prob}.")
else:
    print("Better luck next time!!")
print(f"The computer choice was {pick} and the user choice was {choice}. Its probability is {prob}.")