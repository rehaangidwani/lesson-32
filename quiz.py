import random
class fruitquiz:
    def __init__(self):
        self.fruits={"Mango":"yellow","Grapes":"green","Banana":"yellow","kiwi":"green","Cherries":"red"}
    def quiz(self):
      while True:
        fruit,colour=random.choice(list(self.fruits.items()))
        print("whats the colour of",fruit)
        answer=input()
        if answer.lower()==colour:
            print("its an correct one")
        else:
            print("its an incorrect answer")
        restart=int(input("do you want to play agian(0-No,1-Yes)"))
        if restart==0:
            break
ob=fruitquiz()
print("welcome to the fruit quiz")
ob.quiz()

        