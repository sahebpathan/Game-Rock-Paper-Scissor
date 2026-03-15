import random as r
''' 
Rock vs Paper --> Paper wins
Rock vs Scissor --> Rock wins
Scissor vs Paper --> Scissor wins
'''

while True:
  li = ['Rock', 'Paper', 'Scissor'] 
  Ucount = 0
  Ccount = 0
  print("\n\n\t--: Rock | Paper | Scissor Game :--")
  n=int(input('''
      kya aap game start karna chahte hai ?
          1. Yes | start
          2. No  | Exit
      '''))
  if n==1:
    for i in range(1,6):
      print(f"\nRound {i} :", end=" ")
      ch = int(input('''Pleas choose any one:
          1. Rock
          2. Paper
          3. Scissor
      '''))
      if ch==1:
        Uchoice = "Rock"
      elif ch == 2:
        Uchoice = "Paper"
      elif ch == 3:
        Uchoice = "Scissor"
        
      Cchoice = r.choice(li)

      if Uchoice == Cchoice:
        print("\n\tyou select: ", Uchoice)
        print("\tComputer select: ", Cchoice)
        print("\tGame Draw...")
        Ucount += 1
        Ccount += 1
      elif (Uchoice == "Rock" and Cchoice == "Scissor") or (Uchoice == "Paper" and Cchoice == "Rock") or (Uchoice == "Scissor" and Cchoice == "Paper") :
        print("\n\tyou select: ", Uchoice)
        print("\tComputer select: ", Cchoice)
        print("\tYou Win...")
        Ucount += 1
      else :
        print("\n\tyou select: ", Uchoice)
        print("\tComputer select: ", Cchoice)
        print("\tComputer Win...")
        Ccount += 1

    print("\n\t-- Game Analysis --")
    print("\tYour Score: ", Ucount)
    print("\tComputer Score: ", Ccount)
    print()
    if Ucount > Ccount :
      print("\tYou are winner")
    else : 
      print("\tYou'r not win..")


  elif n==2:
    break
  else:
    print("invalid choice")

