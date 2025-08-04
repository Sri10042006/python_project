import randompa

   
while True:
    user = input(" Enter your choice (rock ,paper,scissor) or quit :").lower()
    options =["rock","paper","scissor"]
    b=random.choice(options)
    
    if  user == "quit":
        print("Thank you !")
        break
        
    if user not in options:
        print ("invalid entry ,please enter again")
        continue
    
    print(f"You:{user}") 
    print(f"computer:{b}")

    if user == b:
        print("It is tie")
    elif user == "rock" and b =="scissor" :
        print("You win !")
    elif user == " rock" and b == "paper":
        print ("you win!")
    elif user == " paper" and b == "scissor":
        print (" computer  win!")
    elif user == " paper" and b == "rock":
        print(" computer  win!")
    elif user == " scissor" and b == "rock":
        print(" computer  win!")
    else:
        print ("You win!")
    
  