import random
#for game rules 
print("Welcome to a Game ")
print("Game rules :- ")
print("Rock vs Sissor --> Rock Wins ")
print("Sissor vs Paper --> Sissor wins ")
print("Paper vs Rock --> paper wins\n " )

#for player choice 

def check_val():
      print("Enter your choice by typeing number :\n 1:Rock \n 2:Paper \n 3:Sissor")
      val=int(input("Enter your choice by typeing a number btn 1 & 3 :"))
      num=random.randint(1,3)
      no=3
      while  no < val:
             print("Enter a number between 1 and 3 !!!")
             val=int(input("Enter your choice by typeing a number btn 1 & 3 :"))
      if(val==1):
             print("You choose Rock ")
      if(val==2):
             print("You choose Paper")
      if(val==3):
             print("You choose Sissor")

      if(num==1):
               print("Computer choose Rock ")
      if(num==2):
               print("Computer choose Paper ")
      if(num==3):
               print("Computer choose Sissor ")
      print("\n")
      if(val==num):
              print("GAME IS DRAW !!!")
      elif((val==1 and num==2) or ( val==2 and num==3) or (val==3 and num==1) ):
              print("YOU LOOSE !!!")
      else:
              print("YOU WIN !!!")
    
check_val()  


#add new feature in a project and changing with new feature 

def check_game():
        print("GAME OVER !!")
        print("DO YOU LIKE A GAME")


check_game()

def add_scor():
        print("adding score in game")

add_scor()