import os
import time

# Welcome :)
print()
sentence = "\t Welcome to TIC TAC TOE World !!!"

for char in sentence:
    print(char, end='', flush=True)
    time.sleep(0.1)

print()

# Introduction for the board
print("\n")
print('\t___________________')
print("\t|     |     |     |")
print("\t|  1  |  2  |  3  |")
print('\t|_____|_____|_____|')
print("\t|     |     |     |")
print("\t| 4   |  5  |  6  |")
print('\t|_____|_____|_____|')
print("\t|     |     |     |")
print("\t|  7  |  8  |  9  |")
print('\t|_____|_____|_____|')
print("\n")


# Display board
def print_board(values):
    print("\n")
    print('\t _____ _____ _____')
    print("\t|     |     |     |")
    print("\t|  {}  |  {}  | {}   |".format(values[0], values[1], values[2]))
    print('\t|_____|_____|_____|')
    print("\t|     |     |     |")
    print("\t| {}   |  {}  |  {}  |".format(values[3], values[4], values[5]))
    print('\t|_____|_____|_____|')
    print("\t|     |     |     |")
    print("\t|  {}  |  {}  |  {}  |".format(values[6], values[7], values[8]))
    print('\t|_____|_____|_____|')
    print("\n")


# Check the win
def check_win(values, player):
    win_conditions = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                      (0, 3, 6), (1, 4, 7), (2, 5, 8),
                      (0, 4, 8), (2, 4, 6)]
    for condition in win_conditions:
        if values[condition[0]] == values[condition[1]] == values[condition[2]] != ' ':
            return True
    return False


# Check the draw
def check_draw(values):
    return ' ' not in values


# save_game_history
def save_game_history():
    with open("game_history.txt", "a") as file:
        file.write(f"Player 1 wins: {player1_wins}\n")
        file.write(f"Player 2 wins: {player2_wins}\n")
        file.write(f"Draws: {draws}\n")
        file.write("====================\n")

    with open("game_history.html", "a") as f:
        f.write(f"<p>Player 1 wins: {player1_wins}</p>\n")
        f.write(f"<p>Player 2 wins: {player2_wins}</p>\n")
        f.write(f"<p>Draws: {draws}</p>\n")
        f.write("<p>====================</p>\n")
        # Add a horizontal rule to separate game results
        f.write("<hr/>\n")
        f.write("</body></html>\n")
        f.write("<p>====================</p>\n")


# View_game_history
def view_game_history():
    if os.path.exists("game_history.txt"):
        with open("game_history.txt", "r") as file:
            print(file.read())
    else:
        print("No game history found")


# Initialize the results
player1_wins = 0
player2_wins = 0
draws = 0


# Play game

def play_game():
    global player1_wins, player2_wins, draws
    values = [' ' for _ in range(9)]
    players = ['Player 1', 'Player 2']
    symbols = ['X', 'O']
    current_player = 0
    game_over = False

    print("====== Player 1 your symbol is X ======")
    print("====== Player 2 your symbol is O ======")

    while not game_over:
        print_board(values)
        try:
            move = int(input(f"{players[current_player]}, Enter your move (1-9): ")) - 1
            if move < 0 or move >= 9:
                print("Invalid move. Try again.")
                continue
            if values[move] == ' ':
                values[move] = symbols[current_player]
                if check_win(values, symbols[current_player]):
                    print_board(values)
                    print(f"Player {players[current_player]} wins!")

                    if current_player == 0:
                        player1_wins += 1

                    else:
                        player2_wins += 1
                    game_over = True

                elif check_draw(values):
                    print_board(values)
                    print("The game is a draw!")

                    draws += 1
                    game_over = True
                else:
                    current_player = 1 - current_player
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9.")

    save_game_history()


def main_menu():
    while True:
        print("1. Play Game")
        print("2. View Game History")
        print("3. Exit")
        choice = input("Enter your choice: ")
        print()
        if choice == '1':
            play_game()
        elif choice == '2':
            view_game_history()
        elif choice == '3':
            print("\t Thank You for playing TIC TAC TOE !")
            break
        else:
            print("Invalid choice. Try again.")


main_menu()
