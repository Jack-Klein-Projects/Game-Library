import random

def play_rock_paper_scissors():
    play_again = True
    while play_again:
        human_move = get_human_move()
        if human_move == 'exit':
            play_again = False
        else:
            computer_move = get_computer_move()
            game_status = check_win(human_move, computer_move)
            print_win(game_status, human_move, computer_move)
    print("Hope you had fun!")

    
def get_human_move():
    user_input = input("Rock, Paper, or Scissors? (\'EXIT\' when you are done)").lower()
    if user_input == 'r':
        user_input = 'rock'
    elif user_input == 'p':
        user_input = 'paper'
    elif user_input == 's':
        user_input = 'scissors'
    if user_input != 'rock' and user_input != 'paper' and user_input != 'scissors' and user_input != 'exit':
        print("That's not one of the options! Try again")
        return get_human_move()
    return user_input
    

def get_computer_move():
    num = random.randint(1, 3)
    if num == 1:
        return 'rock'
    elif num == 2:
        return 'paper'
    else:
        return 'scissors'
    
def check_win(human_move, computer_move):
    """
    (str, str) --> int
    Takes in the human and computer moves. If the game is a tie returns 0. If Human wins returns 1. If computer wins returns -1.
    """
    if human_move == computer_move:
        return 0
    elif human_move == 'rock' and computer_move == 'scissors':
        return 1
    elif human_move == 'paper' and computer_move == 'rock':
        return 1
    elif human_move == 'scissors' and computer_move == 'paper':
        return 1
    else:
        return -1

def print_win(winner, human_move, computer_move):
    """
    (int) --> None
    This function takes in the result of the game and prints out text displaying the winner.
    """
    bold = "\033[1m"
    clear_formatting = "\033[0m"

    if winner == 0:
        print(f"You and the computer both chose {bold + human_move.upper() + clear_formatting}. The game is a Tie!")
    elif winner == 1:
        print(f"You chose {bold + human_move.upper().upper() + clear_formatting} and the computer chose {bold + computer_move.upper().upper() + clear_formatting}. You Win!")
    else:
        print(f"You chose {bold + human_move.upper().upper() + clear_formatting} and the computer chose {bold + computer_move.upper().upper() + clear_formatting}. You Lose!")
