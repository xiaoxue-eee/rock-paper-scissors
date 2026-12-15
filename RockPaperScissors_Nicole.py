import random 



def start_game():

    print("------------------------------------------------------------------" 
    "\n 0 for Rock \t 1 for Paper \t 2 for Scissors \t 9 to Exit \n " 
    "------------------------------------------------------------------")

    user_win = 0
    computer_win = 0

    while (True):   
        computer = random.randint(0,2)
        user = int(input("Input your number: "))

    #Rock
        if user == 0:             
            if computer == 1:
                print("Computer wins! Paper beats rock")
                computer_win += 1 
            elif computer == 2:
                print("You win! Rock beats scissors")
                user_win += 1
            else:
                print("It's a draw!")
       
    #Paper 
        elif user == 1: 
            if computer == 0:
                print("You win! paper beats rock.")
                user_win += 1 
            elif computer == 2:
                print("Computer wins! Scissors beats paper.")
                computer_win += 1
            else:
                print("It's a draw!")


        elif user == 2: 
            if computer == 0: 
                print("Computer wins! Rock beats scissors.")
                computer_win += 1 
            elif computer == 1:
                print("You win! Scissors beats paper.")
                user_win += 1 
            else: 
                print("It's a draw!")

        elif user == 9: #1
            print("Game exited")
            break
    print(f"You won {user_win} times, Computer has won {computer_win} times.")
   
#Main Program

start_game()
