import random

class TicTacToe:
    """
    This class will allow the user to play a game of TicTacToe
    against a computer and against another human
    """
    
    def __init__(self, number_of_players = 2, board_type = '2'):
        self.underline = "\033[4m"
        self.bold = "\033[1m"
        self.clear_formatting = "\033[0m"
        self.red = "\033[0;31m"
       
        self.number_of_players = number_of_players
        self.board_option1 = [['-', '-', '-'],\
                              ['-', '-', '-'],\
                              ['-', '-', '-']]
        self.board_option2 = [['1', '2', '3'],\
                              ['4', '5', '6'],\
                              ['7', '8', '9']]
        self.board_chosen = board_type
        self.play_again = True        
        self.change_settings = True
        if self.board_chosen == '1':
            self.current_board = self.board_option1
        else:
            self.current_board = self.board_option2

    def welcome(self):
        print("\n" + self.bold + self.underline + "Welcome to TicTacToe!" + self.clear_formatting)

    def print_board(self):
        for row in range(len(self.current_board)):
            for col in range(len(self.current_board)):
                if col < len(self.current_board) - 1:
                    print(self.current_board[row][col] + ' | ', end='')
                else:
                    print(self.current_board[row][col])
            if row < len(self.current_board) - 1:
                print('---------')
    
    def human_move(self):
        if self.turn % 2 == 1:
            self.move = 'X'
        else:
            self.move = 'O'
        
        self.valid_move = False
        while not self.valid_move:
            if self.board_chosen == '1':
                placement = input("Where would you like to go? Input as a tuple: (Row,Col)\nUser entered:\t")
                coordinates = placement.split(',')
                self.placement_row = int(coordinates[0].replace('(', ''))
                self.placement_col = int(coordinates[1].replace(')', ''))
            else:
                placement = int(input("where would you like to go? Enter an integer from 1 to 9\nUser entered:\t"))
                self.placement_row = (placement - 1) // 3
                self.placement_col = (placement - 1) % 3
            self.check_legal_move()

        self.current_board[self.placement_row][self.placement_col] = self.move
        self.turn += 1        

    def check_legal_move(self):
        
        if self.placement_row != 0 and self.placement_row != 1 and self.placement_row != 2 or self.placement_col != 0 and self.placement_col != 1 and self.placement_col != 2:
            self.print_board()
            print("That's not even a space on the board! Try again silly.")
        else:
            if self.current_board[self.placement_row][self.placement_col] != 'X' and self.current_board[self.placement_row][self.placement_col] != 'O':
                self.valid_move = True
                self.list_of_legal_moves.remove(self.placement_row * 3 + self.placement_col + 1)
            else:
                self.print_board()
                print("That's not a legal move! Try something else.")

    def computer_random(self):
        #update a list of legal moves and have one selected at random
        num_options = len(self.list_of_legal_moves)
        index = random.randint(1, num_options) - 1
        computer_move = self.list_of_legal_moves[index]
        self.list_of_legal_moves.pop(index)
        if self.turn % 2 == 1:
            self.move = 'X'
        else:
            self.move = 'O'
        
        self.placement_row = (computer_move - 1) // 3
        self.placement_col = (computer_move - 1) % 3
        self.current_board[self.placement_row][self.placement_col] = self.move
        self.turn += 1 


    def check_win(self):
        if self.current_board[0][0] == self.current_board[0][1] == self.current_board[0][2] != '-':
            self.win = True
        elif self.current_board[1][0] == self.current_board[1][1] == self.current_board[1][2] != '-':
            self.win = True
        elif self.current_board[2][0] == self.current_board[2][1] == self.current_board[2][2] != '-':
            self.win = True
        elif self.current_board[0][0] == self.current_board[1][0] == self.current_board[2][0] != '-':
            self.win = True
        elif self.current_board[0][1] == self.current_board[1][1] == self.current_board[2][1] != '-':
            self.win = True
        elif self.current_board[0][2] == self.current_board[1][2] == self.current_board[2][2] != '-':
            self.win = True
        elif self.current_board[0][0] == self.current_board[1][1] == self.current_board[2][2] != '-':
            self.win = True
        elif self.current_board[0][2] == self.current_board[1][1] == self.current_board[2][0] != '-':
            self.win = True
    
    def adjust_settings(self):
        user_input = None
        while user_input != '0' and user_input != '1' and user_input != '2':
            user_input = input("How many human players are there? (0, 1, or 2)\nUser entered:\t")
        self.number_of_players = int(user_input)
        print("Option 1:")
        print(self.board_option1[0])
        print(self.board_option1[1])
        print(self.board_option1[2])
        print("Option2:")
        print(self.board_option2[0])
        print(self.board_option2[1])
        print(self.board_option2[2])
        user_input = None
        while user_input != '1' and user_input != '2':
            user_input = input("Which board would you prefer? Enter 1 or 2\nUser entered:\t")
        self.board_chosen = user_input
        if self.board_chosen == '1':
            self.current_board = self.board_option1
        else:
            self.current_board = self.board_option2
        self.change_settings = False

    def reset(self):
        if self.board_chosen == '1':
            for row in range(len(self.current_board)):
                for col in range(len(self.current_board)):
                    self.current_board[row][col] = '-'
        else:
            num = 1
            for row in range(len(self.current_board)):
                for col in range(len(self.current_board)):
                    self.current_board[row][col] = str(num)
                    num += 1
        self.turn = 1
        self.win = False
        self.list_of_legal_moves = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    def human_game(self):
        for i in range(9):
            self.print_board()
            self.human_move()
            self.check_win()
            if self.win:
                self.print_board()
                break
        if self.win:
            if self.turn % 2 == 0:
                print("Player 1 wins!")
            else:
                print("Player 2 wins!")
        else:
            print("The game is a tie!")

    def human_vs_computer(self):
        #flip a coin to see who goes first
        print("Flipping a coin to see who goes first")
        coin = random.randint(0,1)
        move_count = 0
        human_move = False
        if coin == 0:
            self.print_board()
            self.human_move()
            move_count += 1
        while move_count < 9:
            if human_move:
                self.print_board()
                self.human_move()
                human_move = False
            else:
                self.computer_random()
                human_move = True
            self.check_win()
            move_count += 1
            if self.win:
                self.print_board()
                break


        if self.win:
            if human_move:
                print("Computer Wins!")
            else:
                print("You Win!")
        else:
            print("The game is a tie!")
    
    def computer_vs_computer(self):
        for i in range(9):
            self.print_board()
            self.computer_random()
            self.check_win()
            if self.win:
                self.print_board()
                break
        if self.win:
            if self.turn % 2 == 0:
                print("Computer 1 wins!")
            else:
                print("Computer 2 wins!")
        else:
            print("The game is a tie!")

    def play_tictactoe(self):
        self.welcome()
        while self.play_again:      
            self.reset()
            if self.change_settings:
                self.adjust_settings()
                self.change_settings = False
            if self.number_of_players == 2:
                self.human_game()
            elif self.number_of_players == 1:
                self.human_vs_computer()
            elif self.number_of_players == 0:
                self.computer_vs_computer()

            play = None
            while play != 'y' and play != 'n':
                play = input("Would you like to play again? (y/n)\nUser entered:\t")
            if play == 'n':
                self.play_again = False
                break
            settings = None
            while settings != 'y' and settings != 'n':
                settings = input("Would you like to change any settings? (y/n)\nUser entered:\t")
            if settings == 'y':
                self.change_settings = True

        print(self.bold + self. underline + "Come back any time!" + self.clear_formatting)
            

