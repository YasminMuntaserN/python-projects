import random

def is_win(user, computer):
    return (
        (user == 1 and computer == 3) or 
        (user == 2 and computer == 1) or 
        (user == 3 and computer == 2)    
    )

def play_game():
    rounds = 3
    choices = ['Rock', 'Paper', 'Scissors']
    user_wins = 0
    computer_wins = 0

    print('Welcome to Rock Paper Scissors Game!')
    print('You have 3 rounds to play against the computer.')
    print('Rock beats Scissors, Scissors beats Paper, Paper beats Rock.\n')

    while rounds > 0:
        try:
            my_choice = int(input('Enter Your Choice: 1 (Rock), 2 (Paper), 3 (Scissors): '))
            if my_choice not in [1, 2, 3]:
                print("Invalid choice, please choose 1, 2, or 3.\n")
                continue
        except ValueError:
            print("Please enter a valid number (1, 2, or 3).\n")
            continue

        computer_choice = random.randint(1, 3)

        print(f'Your Choice: {choices[my_choice-1]} | Computer Choice: {choices[computer_choice-1]}')

        if my_choice == computer_choice:
            print('It’s a tie!')
        elif is_win(my_choice, computer_choice):
            print('You Win this round!')
            user_wins += 1
        else:
            print('You Lose this round!')
            computer_wins += 1

        rounds -= 1
        print(f'Rounds left: {rounds}\n')

    print("\n Final Result : ")
    if user_wins > computer_wins:
        print('Congratulations! You won the game ')
    elif user_wins < computer_wins:
        print('You lost the game !')
    else:
        print('It’s a tie overall!')

play_game()
