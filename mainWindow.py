from PySide6.QtWidgets import QMainWindow,QApplication,QPushButton,QMessageBox
from PySide6.QtCore import Qt
from functools import partial
from ui_mainWindow import Ui_Form
from tic_toc_toe import TicTocToe


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.game = TicTocToe()
        self.buttons = []
        for i in range(9):
            button : QPushButton = getattr(self.ui,f"button_{i}")
            button.clicked.connect(partial(self.play,button))
            self.buttons.append(button)

    def reStart(self):
        self.game.reset()
        for btn in self.buttons:
            btn.setText("")
            btn.setStyleSheet("")
        self.ui.lbl_player1.setText(f"Player 1 wins = {self.game.player1.win_count}")
        self.ui.lbl_player2.setText(f"Player 2 wins = {self.game.player2.win_count}")
        self.ui.lbl_turn.setText("Player Turn = Player 1")

                    

    def play(self,button:QPushButton):
        if self.game.turn == self.game.player1:
            for i in range(9):
                if self.buttons[i] == button and self.game.gameBoard[i] == '-':
                    button.setText(self.game.player1.icon)
                    button.setStyleSheet(f"color:{self.game.player1.color};background-color:{self.game.player1.background_color}")
                    self.game.gameBoard[i] = 'X'
                    self.game.turn = self.game.player2
                    self.ui.lbl_turn.setText("Player Turn = Player 2")
                    if self.game.check_game() == "X":
                        QMessageBox.information(self, "Victory", "Player 1 wins!")
                        self.game.player1.win_count += 1
                        self.reStart()
                    elif self.game.check_game() == "Draw":
                        QMessageBox.information(self, "Draw", "Draw!!!!!")
                        self.reStart()

        else:
            for i in range(9):
                if self.buttons[i] == button and self.game.gameBoard[i] == '-':
                    button.setText(self.game.player2.icon)
                    button.setStyleSheet(f"color:{self.game.player2.color};background-color:{self.game.player2.background_color}")
                    self.game.gameBoard[i] = 'O'
                    self.game.turn = self.game.player1
                    self.ui.lbl_turn.setText("Player Turn = Player 1")
                    if self.game.check_game() == "O":
                        QMessageBox.information(self, "Victory", "Player 2 wins!")
                        self.game.player2.win_count += 1
                        self.reStart()
                    elif self.game.check_game() == "Draw":
                        QMessageBox.information(self, "Draw", "Draw!!!!!")
                        self.reStart()
            
app = QApplication([])
main = MainWindow()
main.show()
app.exec()