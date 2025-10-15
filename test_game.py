import pytest
from game import empty_board, initialize_board, move_left, move_right, move_up, move_down, any_moves_left, reached_target, add_random_tile

def board_from_list(l):
    return [row[:] for row in l]

def test_empty_board():
    b = empty_board(3)
    assert b == [[0,0,0],[0,0,0],[0,0,0]]

def test_initialize_board_has_two_tiles():
    b = initialize_board(4)
    flat = sum(b, [])
    assert sum(1 for v in flat if v in (2,4)) == 2

def test_move_left_simple_merge():
    b = board_from_list([[2,2,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]])
    nb, gain, changed = move_left(b)
    assert nb[0][0] == 4
    assert gain == 4
    assert changed

def test_move_right_simple_merge():
    b = board_from_list([[0,0,2,2]])
    nb, gain, changed = move_right(b)
    assert nb[0][-1] == 4
    assert gain == 4

def test_move_up_simple_merge():
    b = board_from_list([[2,0,0,0],[2,0,0,0],[0,0,0,0],[0,0,0,0]])
    nb, gain, changed = move_up(b)
    assert nb[0][0] == 4
    assert gain == 4

def test_move_down_simple_merge():
    b = board_from_list([[0,0,0,0],[0,0,0,0],[2,0,0,0],[2,0,0,0]])
    nb, gain, changed = move_down(b)
    assert nb[-1][0] == 4
    assert gain == 4

def test_any_moves_left_no_moves():
    b = board_from_list([[2,4],[8,16]])
    assert not any_moves_left(b)

def test_reached_target_true():
    b = board_from_list([[0,2048]])
    assert reached_target(b)

def test_add_random_tile_changes():
    b = empty_board(2)
    b2 = add_random_tile(b)
    flat = sum(b2, [])
    assert any(v in (2,4) for v in flat)
