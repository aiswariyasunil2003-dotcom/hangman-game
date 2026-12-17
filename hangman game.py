# word = "tiger"
# word_lower = word.lower()

# guessed = []
# letter_attempts = 5
# word_attempts = 2

# print("Welcome to Hangman Game!")

# while True:

#     display = ""

#     for letter in word_lower:
#         if letter in guessed:
#             display += letter + " "
#         else:
#             display += "_ "

#     print(display)

#     if "_" not in display:
#         print("You won!!!")
#         print("The word is", word)
#         break

#     guess = input("Enter your guess: ").lower()

#     if len(guess) == 1:

#         if guess in guessed:
#             print("Already guessed!")

#         elif guess in word_lower:
#             print("Correct!")
#             guessed.append(guess)

#         else:
#             print("Wrong letter")
#             guessed.append(guess)
#             letter_attempts -= 1

#             print("Remaining letter attempts =", letter_attempts)

#             if letter_attempts == 0:
#                 print("Game over!")
#                 print("Answer =", word)
#                 break

#     else:
#         if guess == word_lower:
#             print("You won!!!")
#             print("The word is", word)
#             break

#         else:
#             print("You are wrong")
#             word_attempts -= 1

#             print("Remaining word attempts =", word_attempts)

#             if word_attempts == 0:
#                 print("Game over!")
#                 print("Answer =", word)
#                 break