import random as k

num=k.randint(1,101)
while True:
  try:
    p=int(input("guesss a numberr (b/w) 1 to 100:: "))
  except ValueError:
    print("Invalid input. Please enter a number.")
    continue
  if p>num:
    print("too highh!")
  elif p<num:
    print("too loww!")
  elif p==num:
    print("you found the correct numberr!!")
    break
  else:
    print ("Invalid input")
