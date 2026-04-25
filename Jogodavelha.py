from random import randrange

def display_board(board):
    sep = "+-------+-------+-------+"
    for row in board:
        print(sep)
        print("|       |       |       |")
        print(f"|   {row[0]}   |   {row[1]}   |   {row[2]}   |")
        print("|       |       |       |")
    print(sep)

def enter_move(board):
    while True:
        try:
            move = int(input("Digite seu movimento: "))
        except ValueError:
            print("Entrada inválida. Digite um número de 1 a 9.")
            continue

        if move < 1 or move > 9:
            print("Número fora do intervalo. Escolha entre 1 e 9.")
            continue

        row, col = (move - 1) // 3, (move - 1) % 3
        if board[row][col] in ('X', 'O'):
            print("Casa já ocupada. Escolha outra.")
            continue

        board[row][col] = 'O'
        break

def make_list_of_free_fields(board):
    return [(r, c) for r in range(3) for c in range(3)
            if board[r][c] not in ('X', 'O')]

def victory_for(board, sign):
    lines = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    ]
    return any(all(c == sign for c in line) for line in lines)

def draw_move(board):
    free = make_list_of_free_fields(board)
    if not free:
        return
    row, col = free[randrange(len(free))]
    board[row][col] = 'X'

board = [
    ['1', '2', '3'],
    ['4', '5', '6'],
    ['7', '8', '9'],
]

board[1][1] = 'X'
display_board(board)

while True:
    enter_move(board)

    if victory_for(board, 'O'):
        display_board(board)
        print("Você ganhou!")
        break

    free = make_list_of_free_fields(board)
    if not free:
        display_board(board)
        print("Empate!")
        break

    draw_move(board)

    if victory_for(board, 'X'):
        display_board(board)
        print("O computador ganhou!")
        break

    if not make_list_of_free_fields(board):
        display_board(board)
        print("Empate!")
        break

    display_board(board)
