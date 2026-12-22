

def print_board(board):
    print("+--<<--+--<<--+--<<--+-Player Y-<<-+--<<--+--<<--+--<<--+")
    print(f"|      |6     |5     |4     |3     |2     |1     |X     |")
    print(f"Y      |  {board['Y']['pits']['6']}   |  {board['Y']['pits']['5']}   |  {board['Y']['pits']['4']}   |  {board['Y']['pits']['3']}   |  {board['Y']['pits']['2']}   |  {board['Y']['pits']['1']}   |      X")
    print("B      |      |      |      |      |      |      |      B")
    print(f"A  {board['Y']['bank']}   +------+------+------+------+------+------+  {board['X']['bank']}   A")
    print("N      |A     |B     |C     |D     |E     |F     |      N")
    print(f"K      |  {board['X']['pits']['A']}   |  {board['X']['pits']['B']}   |  {board['X']['pits']['C']}   |  {board['X']['pits']['D']}   |  {board['X']['pits']['E']}   |  {board['X']['pits']['F']}   |      K")
    print("|      |      |      |      |      |      |      |      |")
    print("+--<<--+--<<--+--<<--+-Player X-<<-+--<<--+--<<--+--<<--+")

def get_move(player, valid_moves, board):
    while True:
        move = input(f"Player {player}, choose move ({'-'.join(valid_moves)}): ").strip().upper()
        if move in valid_moves and board[player]["pits"][move] > 0:
            return move
        print("Invalid move! Play again.")

def game_over(board):
    return all(v == 0 for v in board['X']['pits'].values()) or all(v == 0 for v in board['Y']['pits'].values())

def collect_seeds(board):
    for player in ["X", "Y"]:
        board[player]["bank"] += sum(board[player]["pits"].values())
        board[player]["pits"] = {pit: 0 for pit in board[player]["pits"]}
    return board

def announce_winner(board):
    if board['X']['bank'] > board['Y']['bank']:
        print("Player X wins!")
    elif board['Y']['bank'] > board['X']['bank']:
        print("Player Y wins!")
    else:
        print("It's a tie!")

def share_seeds(player, chosen_pit, board):
    pits, opponent = board[player]["pits"], "Y" if player == "X" else "X"
    seeds, pits[chosen_pit] = pits[chosen_pit], 0

    pit_order = list(pits.keys()) + ["bank"] + list(board[opponent]["pits"].keys())
    pos = pit_order.index(chosen_pit)

    while seeds > 0:
        pos = (pos + 1) % len(pit_order)
        target = pit_order[pos]

        if target == "bank" and player == "Y" or target == "bank" and player == "X":
            board[player]["bank"] += 1
        elif target in pits:
            pits[target] += 1
        else:
            board[opponent]["pits"][target] += 1
        seeds -= 1

    if target in pits and pits[target] == 1:
        opposite_pits = {"1": "F", "2": "E", "3": "D", "4": "C", "5": "B", "6": "A", "A": "6", "B": "5", "C": "4", "D": "3", "E": "2", "F": "1"}
        opposite_pit = opposite_pits[target]
        if board[opponent]["pits"].get(opposite_pit, 0) > 0:
            board[player]["bank"] += pits[target] + board[opponent]["pits"][opposite_pit]
            pits[target] = board[opponent]["pits"][opposite_pit] = 0

    return board

def play_game():
    board = {
        "Y": {
            "pits": {"1": 4, "2": 4, "3": 4, "4": 4, "5": 4, "6": 4},
            "bank": 0
        },
        "X": {
            "pits": {"A": 4, "B": 4, "C": 4, "D": 4, "E": 4, "F": 4},
            "bank": 0
        }
    }
    player_moves = {"Y": ['1', '2', '3', '4', '5', '6'], "X": ['A', 'B', 'C', 'D', 'E', 'F']}
    current_player = "X"

    print_board(board)

    while True:
        move = get_move(current_player, player_moves[current_player], board)
        board = share_seeds(current_player, move, board)
        print_board(board)

        if game_over(board):
            board = collect_seeds(board)
            print_board(board)
            announce_winner(board)
            break

        current_player = "Y" if current_player == "X" else "X"

play_game()
