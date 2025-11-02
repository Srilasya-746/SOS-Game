# Simple SOS Game (Basic Python)
# Made using loops, conditions, and lists

print("🎮 Welcome to the SOS Game!")

# Create a 3x3 board
board = [[" " for _ in range(3)] for _ in range(3)]

# Initialize players
player = 1
score1 = 0
score2 = 0

# Function to print the board
for i in board:
    print(i)

# Game loop
while True:
    print(f"\nPlayer {player}'s turn")
    letter = input("Enter 'S' or 'O': ").upper()

    if letter not in ["S", "O"]:
        print("Invalid input! Please enter S or O.")
        continue

    try:
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))
    except:
        print("Enter numbers only!")
        continue

    if row not in [0, 1, 2] or col not in [0, 1, 2]:
        print("Out of range! Try again.")
        continue

    if board[row][col] != " ":
        print("Cell already taken! Try again.")
        continue

    # Place the letter
    board[row][col] = letter

    # Print updated board
    for i in board:
        print(i)

    # Check for SOS horizontally
    if board[row][0] == "S" and board[row][1] == "O" and board[row][2] == "S":
        print("SOS formed horizontally!")
        if player == 1:
            score1 += 1
        else:
            score2 += 1

    # Check vertically
    if board[0][col] == "S" and board[1][col] == "O" and board[2][col] == "S":
        print("SOS formed vertically!")
        if player == 1:
            score1 += 1
        else:
            score2 += 1

    # Check diagonally (main)
    if board[0][0] == "S" and board[1][1] == "O" and board[2][2] == "S":
        print("SOS formed diagonally!")
        if player == 1:
            score1 += 1
        else:
            score2 += 1

    # Check diagonally (reverse)
    if board[0][2] == "S" and board[1][1] == "O" and board[2][0] == "S":
        print("SOS formed diagonally!")
        if player == 1:
            score1 += 1
        else:
            score2 += 1

    # Check if the board is full
    full = True
    for i in board:
        for j in i:
            if j == " ":
                full = False

    if full:
        print("\n🏁 Game Over!")
        print(f"Player 1 Score: {score1}")
        print(f"Player 2 Score: {score2}")

        if score1 > score2:
            print("🎉 Player 1 Wins!")
        elif score2 > score1:
            print("🎉 Player 2 Wins!")
        else:
            print("🤝 It's a Draw!")
        break

    # Switch turns
    if player == 1:
        player = 2
    else:
        player = 1
