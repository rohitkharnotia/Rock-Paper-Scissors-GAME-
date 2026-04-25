from utlis import choices
from rchoice import cc
def paper():    
    if (choices[1]==cc):
        print("Its Both Paper And the Game Ties")
    elif(choices.index(cc)==2):
        print("You Lost You Chosed Paper cut by Scissor")
    elif(choices.index(cc)==0):
        print("You Won You Chosed Paper and Folded the Rock")