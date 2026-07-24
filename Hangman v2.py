word_list = ["aardvark","baboon","camel"]
#Todo 1 - Randomly choose a word from the word_list
#Todo 2 - Ask the user to guess a letter and assign their
#Todo  3 - Check if the letter the user guessed is wrong or right

import random
word_choice = random.choice(word_list).lower()


def guess_game(word_choice):
    number_turns = 5
    blanks = len(word_choice)*["_"]
    print(f"The word is {blanks}.")
    
    while "_" in blanks and number_turns > 0: 
        letter_guess = input("Guess a letter in the word:")
        
        if letter_guess in word_choice:
            print("Yes, the letter is in the word!")
            idx = word_choice.index(letter_guess)
            blanks[idx] = letter_guess.replace("_",letter_guess)
            print(blanks)
            print(word_choice) #for tracking only

            if "_" not in blanks:
                print("You've guess the word!")
                return
            
        else:
            print("Oops, guess again.")
            number_turns -= 1
            print(f"Turns remaining : {number_turns}")

    if number_turns == 0: 
        print("Sorry you lost.")

guess_game(word_choice)