"""
Tic Tac Toe Player
"""

import math
from xml.sax.handler import all_properties
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


#If action count is even then return player chance as X.
#If action count is odd then return player chance as O.
def player(board):
    """
    Returns player who has the next turn on a board.
    """
    actionCount = 0
    for row in range(len(board)):
        for col in range(len(board)):
            if board[row][col] == EMPTY:
                continue
            else:
                actionCount += 1

    if(actionCount % 2 == 0):
        return X
    else:
        return O



def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    all_possibleActions = set()

    for row in range(len(board)):
        for col in range(len(board)):
            if board[row][col] == EMPTY:
                all_possibleActions.add((row,col))

    return all_possibleActions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action not in actions(board):
        raise Exception("Invalid action")

    row, col = action

    board_copy = copy.deepcopy(board)
    board_copy[row][col] = player(board)
    return board_copy



#Check Winner using helper Functions.
def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for player in [X, O]:
        if (checkRow(board, player) or
                checkCol(board, player) or
                checkFirstDiag(board, player) or
                checkSecondDiag(board, player)):
            return player
    return None

def checkRow(board , player):
    for row in range(len(board)):
        if board[row][0] == player and board[row][1] == player and board[row][2] == player :
            return True
    return False

def checkCol(board , player):
    for col in range(len(board)):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player :
            return True
    return False

def checkFirstDiag(board , player):
    if board[0][0] == player and board[1][1] == player and board[2][2] == player :
        return True
    else:
        return False

def checkSecondDiag(board , player):
    if board[0][2] == player and board[1][1] == player and board[2][0] == player :
        return True
    else:
        return False


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    #If there is winner return true
    if(winner(board)):
        return True

    #Check if any cell is empty and return false in case.
    for row in range(len(board)):
        for col in range(len(board)):
            if board[row][col] == EMPTY:
                return False

    return True

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winn = winner(board)

    if winn == X:
        return 1
    elif winn == O:
        return -1
    else:
        return 0

def maxValue(board):

    if terminal(board):
        return utility(board) , None

    v = -math.inf

    best_action = None

    # find maximum value among the values returned by the minValue function
    for action in actions(board):
        min_val, _  = minValue(result(board, action))

        if min_val > v:
            v = min_val
            best_action = action

    return v , best_action

def minValue(board):

    if terminal(board):
        return utility(board) , None

    v = +math.inf

    best_action = None

    # find minimum value among the values returned by the maxValue function
    for action in actions(board):
        max_val , _ = maxValue(result(board, action))

        if max_val < v:
            v = max_val
            best_action = action

    return v , best_action

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board):
        return None

    optimal_action = None

    if player(board) == X:
        _ , optimal_action = maxValue(board)

    if player(board) == O:
        _ , optimal_action = minValue(board)

    return optimal_action
