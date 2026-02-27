# Question 1 - Number Guessing Game

winning_number = 1000
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    guess = int(input('Enter your guess: '))
    attempts += 1

    if guess == winning_number:
        print('Won')
        break
    elif attempts < max_attempts:
        print('Wrong..! Try again')
    else:
        print('Wrong..! Times up')
