from player import Player
from operator import itemgetter

class TicTocToe:
    def __init__(self):
        self.player1 = Player("blue","X","#40D7F1")
        self.player2 = Player("red","O","#EC6580")
        self.turn = self.player1
        self.gameBoard = ['-'] * 9

    def check_fill_board(self):
        if '-' in self.gameBoard:
            return False
        else:
            return True

    def reset(self):
        self.turn = self.player1
        self.gameBoard = ['-'] * 9

    def check_game(self):
        if self.gameBoard[0] == 'X' and self.gameBoard[1] == 'X' and self.gameBoard[2] == 'X':
            return "X"
        if self.gameBoard[3] == 'X' and self.gameBoard[4] == 'X' and self.gameBoard[5] == 'X':
            return "X"
        if self.gameBoard[6] == 'X' and self.gameBoard[7] == 'X' and self.gameBoard[8] == 'X':
            return "X"
        if self.gameBoard[0] == 'X' and self.gameBoard[3] == 'X' and self.gameBoard[6] == 'X':
            return "X"
        if self.gameBoard[1] == 'X' and self.gameBoard[4] == 'X' and self.gameBoard[7] == 'X':
            return "X"
        if self.gameBoard[2] == 'X' and self.gameBoard[5] == 'X' and self.gameBoard[8] == 'X':
            return "X"
        if self.gameBoard[0] == 'X' and self.gameBoard[4] == 'X' and self.gameBoard[8] == 'X':
            return "X"
        if self.gameBoard[2] == 'X' and self.gameBoard[4] == 'X' and self.gameBoard[6] == 'X':
            return "X"

        if self.gameBoard[0] == 'O' and self.gameBoard[1] == 'O' and self.gameBoard[2] == 'O':
            return "O"
        if self.gameBoard[3] == 'O' and self.gameBoard[4] == 'O' and self.gameBoard[5] == 'O':
            return "O"
        if self.gameBoard[6] == 'O' and self.gameBoard[7] == 'O' and self.gameBoard[8] == 'O':
            return "O"
        if self.gameBoard[0] == 'O' and self.gameBoard[3] == 'O' and self.gameBoard[6] == 'O':
            return "O"
        if self.gameBoard[1] == 'O' and self.gameBoard[4] == 'O' and self.gameBoard[7] == 'O':
            return "O"
        if self.gameBoard[2] == 'O' and self.gameBoard[5] == 'O' and self.gameBoard[8] == 'O':
            return "O"
        if self.gameBoard[0] == 'O' and self.gameBoard[4] == 'O' and self.gameBoard[8] == 'O':
            return "O"
        if self.gameBoard[2] == 'O' and self.gameBoard[4] == 'O' and self.gameBoard[6] == 'O':
            return "O"

        if self.check_fill_board():
            return "Draw"

        return "continue"
    

