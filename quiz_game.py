#python quiz game 
question = ("What is the capital of India?",
    "Which planet is known as the Red Planet?",
    "Who wrote 'Romeo and Juliet'?",
    "What is 5 + 7?",
    "Which animal is known as the King of the Jungle?")



options = (("A. Mumbai", "B. New Delhi", "C. Chennai", "D. Kolkata"),
          ("A. Earth", "B. Venus", "C. Mars", "D. Jupiter"),
          ("A. Charles Dickens", "B. William Shakespeare", "C. J.K. Rowling", "D. Mark Twain"),
          ("A. 10", "B. 11", "C. 12", "D. 13"),
          ("A. Tiger", "B. Elephant", "C. Lion", "D. Leopard")) # 2d tuple

answer = ("B", "C", "B", "C", "C")
guesses = []
score = 0
question_number = 0


#tuple is itterable ...cuz they have indexing 

for question in question:
    print("------------------")
    print(question)
    for option in options[question_number]:
        print(option)


    guess = input("enter your answer ( A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answer[question_number]:
        score += 1
        print("correct!")
    else:
        print("incorrect")
        print(f"the correct ans is {answer[question_number]}")
    question_number += 1
print("---------------------------------")
print("*********************************")
print("answers: ", end="")
for answers in answer:
    print(answers,end="")
print()
print("guess: ", end="")
for guess in guesses:
    print(guess,end="")
print()
score = int(score / len(answer) * 100)
print(f"your score is {score}%")
    