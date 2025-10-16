import TicTacToe
import Wordle2
import Rock_Paper_Scissors

cyan = "\033[0;36m"
red = "\033[0;31m"


tictactoe = TicTacToe.TicTacToe()
wordle = Wordle2.Wordle()
print(wordle.green + wordle.bold + wordle.underline + "\nWelcome to games by Jack Klein!" + wordle.clear_formatting)
user_input = input("\nWhat game would you like to play? (exit when you're done)\n" + red + "User input:\t" + wordle.clear_formatting)
while user_input != 'exit':
    if user_input == "wordle":
        wordle.play_wordle()
    elif user_input == "tictactoe":
        tictactoe.play_tictactoe()
    elif user_input == 'rock paper scissors':
        Rock_Paper_Scissors.play_rock_paper_scissors()
    user_input = input("\nWhat game would you like to play? (exit when you're done)\n" + red + "User input:\t" + wordle.clear_formatting).lower()
print(cyan + wordle.bold + wordle.underline + "Hope you had fun!\n" + wordle.clear_formatting)