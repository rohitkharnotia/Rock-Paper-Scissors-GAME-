from utlis import choices
from rchoice import cc
def scissor():    
    if (choices[2]==cc):
        print("Its Both Scissor And the Game Ties")
    elif(choices.index(cc)==0):
        print("You Lost You Chosed Scissor Smashed by Rock")
    elif(choices.index(cc)==1):
        print("You Won You Chosed Scissor and Cut the Paper")