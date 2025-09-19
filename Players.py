from abc import ABC, abstractmethod

import Piece
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from GameBoard import GameBoard


class Player(ABC):
    def __init__(self, turn):
        self.turn = turn #Turn is meant to be a boolean
        self.won = False
    
    @abstractmethod
    def makeMove(self,row,col,gameBoard):
        pass
    
    

class XPlayer(Player):

    def __init__(self, turn):
        super().__init__(turn)

    def makeMove(self,row,col, gameBoard: 'GameBoard'):
        
        if not self.won :
            return gameBoard.addPiece(row,col, Piece.Piece.X)

    
    


class OPlayer(Player):

    def __init__(self, turn):
        super().__init__(turn)

    def makeMove(self,row,col,gameBoard: 'GameBoard'):
        if not self.won :
            return gameBoard.addPiece(row,col, Piece.Piece.O)


    
     