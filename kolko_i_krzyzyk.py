COMP = "X"
USER = "O"
EMPTY = "-"

WIN_LINES = [
    (0,1,2), (3,4,5), (6,7,8),
    (0,3,6), (1,4,7), (2,5,8),
    (0,4,8), (2,4,6)
]

board = [EMPTY] * 9

# === START MESSAGE ===
print("Tic-Tac-Toe")
print("------------")
print("Computer: X (starts)")
print("You: O")
print("Enter a number 1-9 according to the layout:")
print("1 2 3")
print("4 5 6")
print("7 8 9")
print("Empty cells are shown as '-'")
print()

while True:
    # ====== COMPUTER MOVE ======
    move = -1

    # 1. Immediate win
    for a, b, c in WIN_LINES:
        line = [board[a], board[b], board[c]]
        if line.count(COMP) == 2 and line.count(EMPTY) == 1:
            move = [a, b, c][line.index(EMPTY)]
            break

    # 2. Block user win
    if move == -1:
        for a, b, c in WIN_LINES:
            line = [board[a], board[b], board[c]]
            if line.count(USER) == 2 and line.count(EMPTY) == 1:
                move = [a, b, c][line.index(EMPTY)]
                break

    # 3. Create a fork (two winning chances)
    if move == -1:
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = COMP
                count = 0
                for a, b, c in WIN_LINES:
                    line = [board[a], board[b], board[c]]
                    if line.count(COMP) == 2 and line.count(EMPTY) == 1:
                        count += 1
                board[i] = EMPTY
                if count >= 2:
                    move = i
                    break

    # 4. Block user's fork
    if move == -1:
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = USER
                count = 0
                for a, b, c in WIN_LINES:
                    line = [board[a], board[b], board[c]]
                    if line.count(USER) == 2 and line.count(EMPTY) == 1:
                        count += 1
                board[i] = EMPTY
                if count >= 2:
                    move = i
                    break

    # 5. Center
    if move == -1 and board[4] == EMPTY:
        move = 4

    # 6. Opposite corner
    if move == -1:
        corners = [0, 2, 6, 8]
        opposites = {0: 8, 2: 6, 6: 2, 8: 0}
        for c in corners:
            if board[c] == USER and board[opposites[c]] == EMPTY:
                move = opposites[c]
                break

    # 7. Any corner
    if move == -1:
        for c in [0, 2, 6, 8]:
            if board[c] == EMPTY:
                move = c
                break

    # 8. Any side
    if move == -1:
        for i in [1, 3, 5, 7]:
            if board[i] == EMPTY:
                move = i
                break

    board[move] = COMP

    # Check computer win
    comp_won = False
    for a, b, c in WIN_LINES:
        if board[a] == COMP and board[b] == COMP and board[c] == COMP:
            comp_won = True
            break
    if comp_won:
        for i in range(0, 9, 3):
            print("".join(board[i:i+3]))
        print("Loss")
        break

    # Draw?
    full = True
    for p in board:
        if p == EMPTY:
            full = False
            break
    if full:
        for i in range(0, 9, 3):
            print("".join(board[i:i+3]))
        print("Draw")
        break

    # ====== SHOW BOARD ======
    for i in range(0, 9, 3):
        print("".join(board[i:i+3]))

    # ====== USER MOVE ======
    while True:
        print("Enter cell number (1-9): ", end="")
        move_str = input().strip()
        ok = True

        try:
            user_pos = int(move_str)
        except ValueError:
            ok = False

        if ok:
            if user_pos < 1 or user_pos > 9:
                ok = False
            else:
                idx = user_pos - 1
                if board[idx] != EMPTY:
                    ok = False

        if not ok:
            print("Error")
            continue

        board[idx] = USER
        break

    # User win check (shouldn't happen if AI is perfect, but let's keep it)
    user_won = False
    for a, b, c in WIN_LINES:
        if board[a] == USER and board[b] == USER and board[c] == USER:
            user_won = True
            break
    if user_won:
        for i in range(0, 9, 3):
            print("".join(board[i:i+3]))
        print("Win")
        break

    full = True
    for p in board:
        if p == EMPTY:
            full = False
            break
    if full:
        for i in range(0, 9, 3):
            print("".join(board[i:i+3]))
        print("Draw")
        break