import random
n=random.randint(1,100)
a=-1
guesses=0
while(a!=n):
  guesses+=1

  a=int(input("Guess a number:"))
  if(a>n):
   print ("lower no. please")
  elif(a<n):
   print("higher no. please")
print(f"you have guessed the no. in {guesses} guesses")
 