#hangman game

import random

from words_list import words

#dictinary of key:()
hangman_art = {0: ("   ",
                   "   ",
                   "   "),
               1: (" O ",
                   "   ",
                   "   "),
               2: (" O ",
                   " | ",
                   "   "),
               3: (" O ",
                   "/| ",
                   "   "),
               4: (" O ",
                   "/|\\",
                   "   "),
               5: (" O ",
                   "/|\\",
                   "/| "),
               6: (" O ",
                   "/|\\",
                   "/ \\")}
def display_man(wrong_guesses):
    print("------------------------")
    for line in hangman_art[wrong_guesses]:
        print(line)
        print("------------------------")


def display_hint(hint):
    print(" ".join(hint))


def display_answer(answer):
     print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    wrong_guessess = 0
    guessed_letter = set()
    is_running = True #to stop the game / while the game is running

    while is_running:
        display_man(wrong_guessess)
        display_hint(hint)
        guess = input("enter a letter:").lower()


        if len(guess) != 1 or not guess.isalpha():
            print("invaid input")
            continue

        if guess in guessed_letter:
            print(f" {guess} is already in the guessed")
            continue #skips the current loop iteration

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess


        else:
            wrong_guessess += 1

        if "_" not in hint:
            display_man(wrong_guessess)
            display_answer(answer)
            print("YOU WIN")

            is_running = False

        elif wrong_guessess >= len(hangman_art) - 1 :
            display_man(wrong_guessess)
            display_answer(answer)
            print("YOU loose")
            is_running = False




if __name__ == "__main__":
    main()