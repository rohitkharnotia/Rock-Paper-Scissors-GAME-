from utlis import choices
from rchoice import cc
def rock():    
    if (choices[0]==cc):
        print("Its Both Rock And the Game Ties")
    elif(choices.index(cc)==1):
        print("You Lost You Chosed Rock and Folded by Paper")
    elif(choices.index(cc)==2):
        print("You Won You Chosed Rock and Smashed the Scissors")