import random

game_title = "Wordle101"

class wordle_game:
    def __init__(self):
        self.words_list = self.read_words()
        self.word_to_guess = self.random_word(self.words_list)
        self.correct_guesses = []
        self.misplaced_guesses = []
        self.incorrect_guesses = []
        self.max_turns = 5
        self.turns_taken = 0

    def read_words(self):

        words_list = []

        with open(".venv\\words.txt", "r") as file:
            for word in file:
                words_list.append(word.strip())

        return words_list

    def random_word(self, w_list):

        word_to_guess = random.choice(w_list)
        return word_to_guess
    
    def check_guess(self, guess):
        
        for i in range(len(guess)):
            if guess[i] == self.word_to_guess[i]:
                self.correct_guesses.append(guess[i])
            elif guess[i] in self.word_to_guess:
                self.misplaced_guesses.append(guess[i])
            else:
                self.incorrect_guesses.append(guess[i])
                
    def play_game(self):
        print(f"Welcome to {game_title}!")
        print("Try to guess the 5 letter word in 5 turns or less.")
        print("After each guess, you'll get feedback on which letters are correct, misplaced, or incorrect.")
        
        while self.turns_taken < self.max_turns:
            guess = input("Enter your guess: ").lower()
            
            if len(guess) != 5:
                print("Please enter a 5 letter word.")
                continue
            
            self.check_guess(guess)
            self.turns_taken += 1
            
            if guess == self.word_to_guess:
                print(f"Congratulations! You've guessed the word '{self.word_to_guess}' in {self.turns_taken} turns!")
                break
            else:
                print(f"Correct letters: {self.correct_guesses}")
                print(f"Misplaced letters: {self.misplaced_guesses}")
                print(f"Incorrect letters: {self.incorrect_guesses}")
        
        if self.turns_taken == self.max_turns and guess != self.word_to_guess:
            print(f"Game over! The correct word was '{self.word_to_guess}'.")
            
            
if __name__ == "__main__":
    game =  wordle_game()
    game.play_game()
    













