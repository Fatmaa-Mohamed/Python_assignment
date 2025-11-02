import random

def number_guessing_game():
    print('Welcome to Number Guessing Game!\n I\'m thinking of a number between 1 and 100. \n You have 7 attempts.\n')
    attempts = 7
    number = random.randint(1, 100)
    while attempts >= 0: 
        if attempts == 0:
            print(f'Game over. You have finished your attempts')
            input_choice = input('Do you want to play again? (y/n)').lower().strip()
            if input_choice in ['yes', 'y']:
                attempts = 7
            elif input_choice in ['n', 'no']:
                print('Thanks for playing!')
                break
        guess = int(input('Enter your guess: '))
        if guess == number:
            print(f'You\'re right the number is {guess}. You guessed it in {7 - attempts} attempts.')
            break
        elif guess > number:
            attempts -= 1
            print(f'Guess is too high try again. You have {attempts} attempts') 
        elif guess < number:
            attempts -= 1
            print(f'Guess is too low try again. You have {attempts} attempts')    

number_guessing_game()