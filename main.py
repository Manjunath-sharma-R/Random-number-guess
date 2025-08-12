import random
n=random.randint(1,10)

a=-1
guesses=0
while(a !=n):
  
  a=int(input("Guess a number : "))
  if(a>n):
    print("Lower number plz")
    guesses+=1
  elif(a<n):
    print("higher number plz")
    guesses+=1
print(f"you have guessed correct {n} number {guesses} attempts")