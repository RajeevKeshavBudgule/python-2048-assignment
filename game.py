import random
from copy import deepcopy

# Board represented as list of lists of ints. 0 means empty.

def empty_board(n):
    return [[0]*n for _ in range(n)]

def add_random_tile(board):
    n = len(board)
    empties = [(r,c) for r in range(n) for c in range(n) if board[r][c]==0]
    if not empties:
        return board
    r,c = random.choice(empties)
    new = deepcopy(board)
    new[r][c] = 4 if random.random() < 0.1 else 2
    return new

def initialize_board(n=4):
    b = empty_board(n)
    b = add_random_tile(b)
    b = add_random_tile(b)
    return b

def transpose(board):
    n = len(board)
    return [[board[c][r] for c in range(n)] for r in range(n)]

def reverse_rows(board):
    return [list(reversed(row)) for row in board]

def compress_row(row):
    """Slide non-zero values left, without merging. Return new row and changed flag."""
    new = [v for v in row if v!=0]
    changed = len(new) != len(row)
    new += [0]*(len(row)-len(new))
    return new, changed

def merge_row(row):
    """Merge left: combine equal adjacent tiles. Return new row and gained score."""
    gained = 0
    new = row[:]
    n = len(new)
    i = 0
    while i < n-1:
        if new[i] != 0 and new[i] == new[i+1]:
            new[i] *= 2
            gained += new[i]
            new[i+1] = 0
            i += 2
        else:
            i += 1
    return new, gained

def move_left(board):
    n = len(board)
    new_board = []
    total_gain = 0
    changed_any = False
    for row in board:
        compressed, c1 = compress_row(row)
        merged, gain = merge_row(compressed)
        compressed2, c2 = compress_row(merged)
        new_board.append(compressed2)
        total_gain += gain
        if compressed2 != row:
            changed_any = True
    return new_board, total_gain, changed_any

def move_right(board):
    rev = reverse_rows(board)
    moved, gain, changed = move_left(rev)
    return reverse_rows(moved), gain, changed

def move_up(board):
    trans = transpose(board)
    moved, gain, changed = move_left(trans)
    return transpose(moved), gain, changed

def move_down(board):
    trans = transpose(board)
    moved, gain, changed = move_right(trans)
    return transpose(moved), gain, changed

def any_moves_left(board):
    n = len(board)
    # if any zero, moves left
    for r in range(n):
        for c in range(n):
            if board[r][c]==0:
                return True
    # check merges horizontally
    for r in range(n):
        for c in range(n-1):
            if board[r][c] == board[r][c+1]:
                return True
    # check merges vertically
    for c in range(n):
        for r in range(n-1):
            if board[r][c] == board[r+1][c]:
                return True
    return False

def reached_target(board, target=2048):
    for row in board:
        for v in row:
            if v >= target:
                return True
    return False
