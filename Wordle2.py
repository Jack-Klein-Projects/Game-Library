import random

class Wordle:

    def __init__(self):
        self.filename = "/Users/jackklein/Desktop/APS106/Personal Projects/All games/valid-wordle-words-copy.txt"
        self.white = "\033[1;37m"
        #self.grey = "\033[0;37m" this is a lighter grey
        self.grey = "\033[1;30m" #This is a darker grey
        self.green = "\033[0;32m"
        self.yellow = "\033[1;33m"
        self.red = "\033[0;31m"
        self.underline = "\033[4m"
        self.bold = "\033[1m"
        self.clear_formatting = "\033[0m"


    def get_secret_word(self):
        """
        (None) --> None
        This function gets a list of 5 letter words from a preexisting file, and randomly selects one as the secret word.
        It also resets the list of incorrect letters, remaining guesses, and first_guess boolean.
        """
        file = open(self.filename, 'r')
        self.list_of_words = []
        line = file.readline().strip()
        while line != "":
            self.list_of_words.append(line)
            line = file.readline().strip()
        file.close
        self.num_unique_words = len(self.list_of_words)
        index = random.randint(0, self.num_unique_words -1)
        self.secret_word = self.list_of_words[index]
        self.incorrect_letters = []
        self.guesses_remaining = 6
        self.first_guess = True
        self.guess = None
        print("A new word has been selected.")

    def welcome(self):
        print(self.bold + self.underline + "\nWelcome to Wordle." + self.clear_formatting)
        print("Hope you enjoy!")
    
    def get_guess(self):
        self.guess_color = [self.white, self.white, self.white, self.white, self.white]
        valid_guess = False
        while not valid_guess:
            if self.first_guess:
                self.guess = input("What is your first guess?\n" + self.red + "User input:\t" + self.clear_formatting).lower()
                self.first_guess = False
            else: 
                print("You have", self.guesses_remaining, "guesses remaining.")
                self.guess = input("What is your guess?\n" + self.red + "User input:\t" + self.clear_formatting).lower()
            if len(self.guess) > 5:
                print("That's too long! Try guessing a 5 letter word.")
            elif len(self.guess) < 5:
                print("That's too short! Try guessing a 5 letter word.")
            elif not self.guess.isalpha():
                print("You can only use letters! Try guessing a 5 letter word.")
            elif self.guess not in self.list_of_words:
                print("That is not in my list of words! Try guessing a 5 letter word.")
            else:
                valid_guess = True
        self.guesses_remaining -= 1

    def check_guess(self):
        score = 0
        secret_word_list = list(self.secret_word)
        for index in range(5):
            if self.guess[index] == secret_word_list[index]:
                score += 1
                secret_word_list[index] = "-"
                self.guess_color[index] = self.green
        for index in range(5):
            if self.guess_color[index] != self.green:    
                if self.guess[index] in secret_word_list:
                    self.guess_color[index] = self.yellow
                    idx_of_letter = secret_word_list.index(self.guess[index])
                    secret_word_list[idx_of_letter] = '-'
                else:
                    self.guess_color[index] = self.grey
                    if self.guess[index] not in self.incorrect_letters:
                        self.incorrect_letters.append(self.guess[index])
        if score == 5 or self.guesses_remaining == 0:
            self.game_end(score)
        else:
            self.incorrect_letters.sort()
            self.incorrect_letters_string = "".join( self.incorrect_letters)
            self.print_guess()

    def print_guess(self):
        for i in range(5):
            print(self.guess_color[i] + self.guess[i], end = "")
        print(self.white + "\tIncorrect letters: " + self.grey + self.incorrect_letters_string + self.white)

    def game_end(self, score):
        if score == 5:
            print("You Win! " + self.secret_word + " was the correct word.")
        else:
            print("You Lose! " + self.secret_word + " was the secret word. Better luck next time.")
    
    def play_wordle(self):
        self.welcome()
        play_again = True
        while play_again:
            self.get_secret_word()
            play = None
            while self.guess != self.secret_word and self.guesses_remaining > 0:
                self.get_guess()
                self.check_guess()
            while play != 'y' and play != 'n':
                play = input("Would you like to play again? (y/n)\n" + self.red + "User input:\t" + self.clear_formatting)
                if play == 'n':
                    play_again = False
        print("Play again anytime!")