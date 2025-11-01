rock='''
    _______
___/   _____)
      (______)
      (_______)
___   (______)
   \__(____)
''' 

paper='''
    _______
___/   _____)_____
        __________)
        ___________)
___     __________)
   \_____________)
'''
scissor='''
    _______
___/   _____)
      ___________)
      ____________)
___   (______)
   \__(____)
'''
player=int(input("ROCK=0,PAPER=1 or SCISSOR=2 ?:"))
if player==0:
    print(rock)
elif player==1:
    print(paper)
else:
    print(scissor)
import random

pc=random.randint(0,2)
print(f"computer chose {pc}")
if pc==0:
    print(rock)
elif pc==1:
    print(paper)
else:
    print(scissor)

if player==0 and pc==2:
    print("You WIN!")
elif player<pc:
    print("PC WIN!")
elif pc==0 and player==2:
    print("PC WIN!")
elif pc==player:
    print("DRAW!")
else:
    print("You WIN!")

