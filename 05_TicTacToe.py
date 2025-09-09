import random 

class Game:
    who_playerX =''
    who_playerO =''
    playerO =''
    playerX =''
    board = [str(i) for i in range(1, 10)]
    playerX_choices = set()
    playerO_choices = set()
    
    def who_is_winner(playerChoices):
        winning_combinations = [
            {1, 2, 3}, {4, 5, 6}, {7, 8, 9}, 
            {1, 4, 7}, {2, 5, 8}, {3, 6, 9}, 
            {1, 5, 9}, {3, 5, 7}             
        ]
        for combo in winning_combinations:
            if combo.issubset(playerChoices):
                return True
        return False
    
    def print_board():
        for i in range(3):
            print(" | ".join(Game.board[i*3:(i+1)*3]))
            if i < 2:
                print("-" * 9)

    def make_move(board, position, choice):
        if board[position-1].isdigit():
            board[position-1] = choice
            return True
        else:
            print("Cell already taken! Try again.")
            return False

    def take_turn(player_type, symbol, choices):
        if player_type == 'u':
            move = int(input(f"\nPlayer {symbol}, enter your move (1-9): "))
        else:  
            move = random.randint(1, 9)
            while move in Game.playerX_choices or move in Game.playerO_choices:
                move = random.randint(1, 9)
            print(f"\nComputer ({symbol}) chose: {move}")

        if Game.make_move(Game.board, move, symbol):
            choices.add(move)
            Game.print_board()
            if Game.who_is_winner(choices):
                print(f"Player {symbol} wins!")
                return True
        return False

    def read_payer(playerNumber):
        print(f"Player {playerNumber} is 'X' and Player 2 is 'O' , so Who will be Player X ? (user ('u') or computer ('c'))")
        choice = input().lower()
        return choice 
    
    def play_game():
        print("Welcome to Tic Tac Toe!")

        Game.who_playerX = Game.read_payer(1)
        Game.who_playerO = Game.read_payer(2)

        rounds = 4
        Game.print_board()

        while rounds >= 0:
            if Game.take_turn(Game.who_playerX, 'X', Game.playerX_choices):
                return
            if Game.take_turn(Game.who_playerO, 'O', Game.playerO_choices):
                return

            print("_" * 20)
            rounds -= 1

        print("It's a draw!")

Game.play_game()

