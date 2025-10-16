from random import randint


def ask_user(msg):
    try:
        var = int(input(msg))
        if var == 0:
            raise ValueError
    except ValueError:
        print('Please enter a real number !')
        var = ask_user(msg)
    return var


def main():
    print("""
    WELCOME TO THE GAME

    THE GOAL IS TO GUESS THE NUMBER

    Choose a difficulty level:
    1 - Easy
    2 - Medium
    3 - Hard
    4 - Impossible
    """)

    difficulty = ask_user('Enter number: ')
    if difficulty >= 4:
        difficulty = difficulty*5
    max_number = difficulty*50
    number_to_guess = randint(1, max_number)
    print(f'You need to guess the number between 1 and {max_number}')
    guess_the_number = ask_user('Enter a number: ')

    while guess_the_number != number_to_guess:
        if guess_the_number < number_to_guess:
            guess_the_number = ask_user('Too low: ')
        elif guess_the_number > number_to_guess:
            guess_the_number = ask_user('Too high: ')

    print(f'that was {number_to_guess}, you win! ')


if __name__ == "__main__":
    main()
