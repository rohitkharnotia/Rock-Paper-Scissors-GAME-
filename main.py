from utlis import choices
from rock import rock
from paper import paper
from scissor import scissor
def game():
      print("1. Rock\n2. Paper\n3. Scissors")
      ch=int(input("Enter The Choice: "))
      if(ch==1):
            rock()
      elif(ch==2):
            paper()
      elif(ch==3):
            scissor()
      else:
            print("Chosse Valid Option")
game()

 


