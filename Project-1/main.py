# 1 for snake
# -1 for water
# 0 for gun
import random

computer = random.choice([0, 1, -1])



youstr=input("enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
reverse_dict={1:"Snake",-1:"Water",0:"Gun"}
you=youDict[youstr]
print(f"Computer chose : {reverse_dict[computer]}")
print(f"you chose : {reverse_dict[you]}")


if(computer==you):
    print ("Draw!!")
else :
  if(computer==-1 and you==1):
    print("You win")
  elif(computer==-1 and you==0):
    print("You lose!")
  elif(computer == 1 and you==-1):
    print("You lose")
  elif(computer==1 and you==0):
    print("you win")
  elif(computer==0 and you==1):
    print("you lose")
  else:
    print("Something went wrong")