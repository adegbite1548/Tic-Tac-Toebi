import numpy as np 
import pygame
import os
import utils

from Piece import Piece
from typing import TYPE_CHECKING



if TYPE_CHECKING:
    from Players import XPlayer, OPlayer



board_3x3 = pygame.image.load(os.path.join('images','3x3_resized.png')).convert_alpha()
board_3x3_rect = board_3x3.get_rect(center = (400,300))

board_4x4 = pygame.image.load(os.path.join('images','4x4_resized.png')).convert_alpha()
board_4x4_rect = board_4x4.get_rect(center = (400,300))

board_5x5 = pygame.image.load(os.path.join('images','5x5_resized.png')).convert_alpha()
board_5x5_rect = board_5x5.get_rect(center = (400,300))



class GameBoard:

    def __init__(self,size):

        self.size = size
        self.maxTurns = size*size
        self.board = np.full((size,size), Piece.Empty, dtype=Piece) #use this instead of empty so garbage data isnt stored in the board
        self.turnCount = 0
        self.MoveQueue = []
        self.lastRow = 0
        self.lastCol = 0
        self.removeCount  = (self.size - 1)*(self.size - 1)

        self.Piece_font = pygame.font.Font(os.path.join('font','Rumpelstiltskin-EPdj.ttf'),30)

        self.X_text = self.Piece_font.render('X',True , (0,0,255))
        self.O_text = self.Piece_font.render('O',True, (255,0,0))

        

        
    
    def isFull(self):
        
        if self.turnCount == self.maxTurns:
            return True
    
        return False

    def isIndexEmpty(self, row , col):

        if self.board[row, col] == Piece.Empty :
            return True
        
        return False

    def addPiece(self, row, col, piece):
        if not self.isFull() and self.isIndexEmpty(row,col):
            self.board[row, col] = piece
            self.lastRow = row
            self.lastCol = col
            self.turnCount = self.turnCount + 1

            return True
        return False
    

    def checkLineX(self,indexes): #indexes is a list of tuples of rows and columns
            return all([self.board[r,c] == Piece.X for r,c in indexes])
    
    def checkLineO(self,indexes): #indexes is a list of tuples of rows and columns
            return all([self.board[r,c] == Piece.O for r,c in indexes])
    
    def checkWinX(self, xPlayer: 'XPlayer'):

        if not xPlayer.won:
            #Row Check
            if self.checkLineX([(self.lastRow,c) for c in range(self.size)]):
                xPlayer.won = True
            
            #Column Check
            if self.checkLineX([(r,self.lastCol) for r in range(self.size)]):
                xPlayer.won = True
            
            #Diagonal Check
            if self.lastRow == self.lastCol :
                if self.checkLineX([(i,i) for i in range(self.size)]):
                    xPlayer.won = True
                
            #Off-Diagonal Check
            if self.lastRow + self.lastCol == self.size - 1:
                if self.checkLineX([(i, self.size - 1 - i) for i in range(self.size)]):
                    xPlayer.won = True


    def checkWinO(self,oPlayer: 'OPlayer'):

        if not oPlayer.won:

            #Row Check
            if self.checkLineO([(self.lastRow,c) for c in range(self.size)]):
                oPlayer.won = True
            
            #Column Check
            if self.checkLineO([(r,self.lastCol) for r in range(self.size)]):
                oPlayer.won = True
            
            #Diagonal Check
            if self.lastRow == self.lastCol :
                if self.checkLineO([(i,i) for i in range(self.size)]):
                    oPlayer.won = True
                
            #Off-Diagonal Check
            if self.lastRow + self.lastCol == self.size - 1:
                if self.checkLineO([(i, self.size - 1 - i) for i in range(self.size)]):
                    oPlayer.won = True

    def drawGameBoard(self,screen):
        
        if self.size == 3:
            screen.blit(board_3x3,board_3x3_rect)
            pygame.draw.rect(screen, (128,128,128), utils.centered_rect((400,300),(board_3x3_rect.width+5,board_3x3_rect.height+5)), 5, 5)
        elif self.size == 4:
            screen.blit(board_4x4,board_4x4_rect)
            pygame.draw.rect(screen, (128,128,128), utils.centered_rect((400,300),(board_4x4_rect.width+5,board_4x4_rect.height+5)), 5, 5)
        else:
            screen.blit(board_5x5,board_5x5_rect)
            pygame.draw.rect(screen, (128,128,128), utils.centered_rect((400,300),(board_5x5_rect.width+5,board_5x5_rect.height+5)), 5, 5)

    def draw_cursor(self,row, col, cell_size, screen, color):
        rect = pygame.Rect((col * cell_size)+200, (row * cell_size)+100, cell_size, cell_size)
        

        pygame.draw.rect(screen, color, rect, 4)
    
    def draw_Pieces(self,screen, cell_size):

        for (r,c), piece in np.ndenumerate(self.board): # (r,c) = location , piece = actual value

            if piece == Piece.X: # note to self , we use // 2 here so we can further offset the piece to the middle of a cell

                screen.blit(self.X_text, self.X_text.get_rect(center=(200 + c * cell_size + cell_size // 2,100 + r * cell_size + cell_size // 2)))

            elif piece == Piece.O:
                
                screen.blit(self.O_text, self.O_text.get_rect(center=(200 + c * cell_size + cell_size // 2, 100 + r * cell_size + cell_size // 2)))

    def setEmpty(self, row, col):

            self.board[row,col] = Piece.Empty

    def see(self):
        print(self.board)