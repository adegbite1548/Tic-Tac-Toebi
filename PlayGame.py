import pygame
import os
import utils


from GameBoard import GameBoard
from Players import XPlayer, OPlayer
from sys import exit


def reset_game():
    global p1, p2, gameBoard, cursor_row, cursor_col, boardSize, cell_size
    global playing, inTitle, inPlay, onPlay, onSettings, onVS_2P, onVS_TOEBI
    global isPickingBoard, vS_TOEBI

    # Reset flags
    playing = False
    inTitle = True
    inPlay = False
    onPlay = True
    onSettings = False
    onVS_2P = False
    onVS_TOEBI = False
    isPickingBoard = False
    vS_TOEBI = False

    # Reset board and players
    boardSize = 3
    cell_size = 400 // boardSize
    gameBoard = GameBoard(boardSize)
    cursor_row, cursor_col = 0, 0

    # Reset players
    p1 = XPlayer(True)
    p2 = OPlayer(False)



pygame.init()

#Game details

pygame.display.set_caption('TIC TAC TOEBI!')
pygame.display.set_icon(pygame.image.load(os.path.join('images','icon.jpeg')).convert_alpha())

running = True
inTitle = True
playing = False
clock = pygame.time.Clock()
boardSize = 3 #Placeholder for varying board size


background_surface = pygame.image.load(os.path.join('images','Background_resized.jpg')).convert_alpha()

#Title screen texts
title_font = pygame.font.Font('font/SuperPixel-m2L8j.ttf', 40)
PLAY_font  = pygame.font.Font('font/CyberHorizon-ARAvL.ttf',30)
Settings_font  = pygame.font.Font('font/CyberHorizon-ARAvL.ttf',15)

angle1 = 20
title_surface_text1 = pygame.transform.rotate(title_font.render('TIC', True, 'Cyan'),angle1)
title_text1_rect = title_surface_text1.get_rect()

angle2 = 0
title_surface_text2 = pygame.transform.rotate(title_font.render('TAC', True, 'Green'),angle2)
title_text2_rect = title_surface_text2.get_rect()

angle3  = -20
title_surface_text3 = pygame.transform.rotate(title_font.render('TOEBI',True, 'Red'), angle3)
title_text3_rect = title_surface_text3.get_rect()

x_text1, y_text1 = 100, 100
x_text2, y_text2 = 350, 50
x_text3, y_text3 = 600, 100

dx_text1, dy_text1 = 5, 5
dx_text2, dy_text2 = 5, 5
dx_text3, dy_text3 = 5, 5

PLAY_text = PLAY_font.render('Play', True, 'Black')
PLAY_rect = PLAY_text.get_rect(center = (395,250))
onPlay = True
inPlay = False

Settings_text = Settings_font.render('Settings', True, 'Black')
Settings_rect = Settings_text.get_rect(center = (395,290))
onSettings = False
inSettings = False

# Settings stuff lol
frames = []
frame_dir = os.path.join('images', 'dancing_dog')
current_index = 0

for filename in sorted(os.listdir(frame_dir)):
    if filename.endswith('.png'):
        full_path = os.path.join(frame_dir, filename)
        frame = pygame.image.load(full_path)
        frames.append(frame.convert_alpha())

settings_music = pygame.mixer.Sound(os.path.join('Music','Space_Base.mp3'))
musicPlaying = False

settings_meme_image = pygame.image.load(os.path.join('images', 'laugh.png')).convert_alpha()

settings_text_font = pygame.font.Font(os.path.join('font','Rumpelstiltskin-EPdj.ttf'),30)
settings_text = settings_text_font.render('No seriously, what did you expect?', True, (50,50,50))
settings_text_rect = settings_text.get_rect(center = (340,505))

VS_2P_text = PLAY_font.render('VS 2P', True, 'Black')
VS_2P_rect = VS_2P_text.get_rect(center = (395,250))
onVS_2P = False

VS_TOEBI_text = PLAY_font.render('VS TOEBI', True, 'Black')
VS_TOEBI_rect = VS_TOEBI_text.get_rect(center = (395,290))
onVS_TOEBI = False
vS_TOEBI = False


isPickingBoard = False
screen3_text = settings_text_font.render('Pick your board size', True, (50,50,50))
screen3_text_rect = screen3_text.get_rect(center = (395,210))

on3by3 = False
text_3x3 = PLAY_font.render('3x3',True,'Black')
text_3x3_rect = text_3x3.get_rect(center = (395,250))

on4by4 = False
text_4x4 = PLAY_font.render('4x4',True,'Black')
text_4x4_rect = text_4x4.get_rect(center = (395,290))

on5by5 = False
text_5x5 = PLAY_font.render('5x5',True,'Black')
text_5x5_rect = text_5x5.get_rect(center = (395,330))


#In-game stuff
cursor_row  = 0
cursor_col = 0
cell_size = 400 // boardSize

p1 = XPlayer(True)
p2 = OPlayer(False)

win_text_font = pygame.font.Font(os.path.join('font','Rumpelstiltskin-EPdj.ttf'),60)

win_text_X = win_text_font.render('X player wins!!', True, (178,34,34))
win_text_X_rect = win_text_X.get_rect(center = (395,300)) 

win_text_O = win_text_font.render('O player wins!!', True, (178,34,34))
win_text_O_rect = win_text_O.get_rect(center = (395,300)) 




while running:

    #Handling inputs
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        
        if event.type == pygame.KEYDOWN:

            if playing:

                if p1.won or p2.won:

                    if event.key == pygame.K_RETURN:
                        reset_game()
                        continue

                if not p1.won and not p2.won:

                    if event.key == pygame.K_UP and cursor_row > 0:
                        cursor_row -= 1
                    elif event.key == pygame.K_DOWN and cursor_row < boardSize - 1:
                        cursor_row += 1
                    elif event.key == pygame.K_LEFT and cursor_col > 0:
                        cursor_col -= 1
                    elif event.key == pygame.K_RIGHT and cursor_col < boardSize - 1:
                        cursor_col += 1
                    elif event.key == pygame.K_RETURN:

                        gameBoard.MoveQueue.append((cursor_row,cursor_col))

                        if p1.turn and p1.makeMove(cursor_row,cursor_col,gameBoard):
                            gameBoard.checkWinX(p1)
                            p1.turn = False
                            p2.turn = True
                        elif p2.turn and p2.makeMove(cursor_row,cursor_col,gameBoard):
                            gameBoard.checkWinO(p2)
                            p2.turn = False
                            p1.turn = True

                
            
            if event.key == pygame.K_DOWN and onPlay:
                onPlay = False
                onSettings = True
        
        
            if event.key == pygame.K_UP and onSettings:
                onPlay = True
                onSettings = False

            if event.key == pygame.K_RETURN and onSettings:
                inSettings = True
                inTitle = False
                onPlay = False
                onSettings = False

            

            if event.key == pygame.K_DOWN and onVS_2P:
                onVS_2P = False
                onVS_TOEBI = True

            if event.key == pygame.K_ESCAPE and isPickingBoard:
                onVS_2P = True
                inPlay = True
                isPickingBoard = False

            elif event.key == pygame.K_ESCAPE and inPlay:
                inPlay = False
                onPlay = True
                inTitle = True
                onVS_2P = False
            

            if event.key == pygame.K_RETURN and on3by3:
                on3by3 = False
                isPickingBoard = False
                playing = True
                gameBoard = GameBoard(boardSize)
            elif event.key == pygame.K_DOWN and on3by3:
                on3by3 = False
                on4by4 = True
            elif event.key == pygame.K_RETURN and on4by4:
                on4by4 = False
                boardSize = 4
                isPickingBoard = False
                playing = True
                cell_size = 400 // boardSize
                gameBoard = GameBoard(boardSize)
            elif event.key == pygame.K_UP and on4by4:
                on3by3 = True
                on4by4 = False
            elif event.key == pygame.K_DOWN and on4by4:
                on5by5 = True
                on4by4 = False
            elif event.key == pygame.K_RETURN and on5by5:
                on5by5 = False
                boardSize = 5
                isPickingBoard = False
                playing = True
                cell_size = 400 // boardSize
                gameBoard = GameBoard(boardSize)
            elif event.key == pygame.K_UP and on5by5:
                on5by5 = False
                on4by4 = True

            if event.key == pygame.K_UP and onVS_TOEBI:
                onVS_TOEBI = False
                onVS_2P = True

            if event.key == pygame.K_RETURN and onPlay:
                inPlay = True
                onVS_2P = True
                inTitle = False
                onPlay = False
                onSettings = False

            elif event.key == pygame.K_RETURN and onVS_2P :
                onVS_2P = False 
                onVS_TOEBI = False
                inPlay = False
                on3by3 = True
                isPickingBoard = True
            elif event.key == pygame.K_RETURN and onVS_TOEBI:
                onVS_2P = False 
                onVS_TOEBI = False
                inPlay = False
                on3by3 = True
                isPickingBoard = True
                vS_TOEBI = True



            if event.key == pygame.K_ESCAPE and inSettings:
                inSettings = False
                onSettings = True
                inTitle = True
            
            

    utils.screen.blit(background_surface,(0,0))
    

    if inTitle:
        #title screen

        if musicPlaying:
            settings_music.stop()
            musicPlaying = False

        utils.screen.blit(title_surface_text1,(x_text1,y_text1))
        utils.screen.blit(title_surface_text2,(x_text2, y_text2))
        utils.screen.blit(title_surface_text3,(x_text3, y_text3))
        utils.screen.blit(PLAY_text,PLAY_rect)
        utils.screen.blit(Settings_text,Settings_rect)

        if onPlay:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,250),(PLAY_rect.width+10,PLAY_rect.height+10)), 5, 5)
        else:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,290),(Settings_rect.width+10,Settings_rect.height+10)), 5, 5)

        

        x_text1 += dx_text1
        y_text1 += dy_text1
        angle1 += 2
        title_surface_text1 = pygame.transform.rotate(title_font.render('TIC', True, 'Cyan'),angle1)
        if x_text1 <= 30 or x_text1 + title_text1_rect.width >= utils.screen_width-30:
            dx_text1 = -dx_text1
        if y_text1 <= 30 or y_text1 + title_text1_rect.height >= utils.screen_height-30:
            dy_text1 = -dy_text1
            



        x_text2 += dx_text2
        y_text2 += dy_text2
        angle2 += 2
        title_surface_text2 = pygame.transform.rotate(title_font.render('TAC', True, 'Green'),angle2)
        if x_text2 <= 30 or x_text2 + title_text2_rect.width >= utils.screen_width-30 :
            dx_text2 = -dx_text2
        if y_text2 <= 30 or y_text2 + title_text2_rect.height>= utils.screen_height-30 :
            dy_text2 = -dy_text2
        

        x_text3 += dx_text3
        y_text3 += dy_text3
        angle3 += 2
        title_surface_text3 = pygame.transform.rotate(title_font.render('TOEBI', True, 'Red'), angle3)
        if x_text3 <= 30 or x_text3 + title_text3_rect.width>= utils.screen_width -30 :
            dx_text3 = -dx_text3
        if y_text3 <= 30 or y_text3 + title_text3_rect.height >= utils.screen_height -30:
            dy_text3 = -dy_text3


        
    elif inSettings:

        if not musicPlaying:
            settings_music.play(loops = -1)
            musicPlaying = True

        current_frame = frames[current_index]
        current_frame_rect = current_frame.get_rect(center = (395,290))


        utils.screen.blit(settings_meme_image,(settings_text_rect.x + settings_text_rect.width,settings_text_rect.y-30))
        utils.screen.blit(settings_text,settings_text_rect)
        utils.screen.blit(frames[current_index], current_frame_rect)
        current_index += 1
        current_index %= len(frames)
    
    elif inPlay:
        
        utils.screen.blit(VS_2P_text,VS_2P_rect)
        utils.screen.blit(VS_TOEBI_text,VS_TOEBI_rect)
        


        if onVS_2P:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,250),(VS_2P_rect.width+10,VS_2P_rect.height+10)), 5, 5)
        else:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,290),(VS_TOEBI_rect.width+10,VS_TOEBI_rect.height+10)), 5, 5)

    elif isPickingBoard:
        
        utils.screen.blit(screen3_text,screen3_text_rect)
        utils.screen.blit(text_3x3,text_3x3_rect)
        utils.screen.blit(text_4x4,text_4x4_rect)
        utils.screen.blit(text_5x5,text_5x5_rect)

        if on3by3:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,250),(text_3x3_rect.width+10,text_3x3_rect.height+10)), 5, 5)
        elif on4by4:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,290),(text_4x4_rect.width+10,text_4x4_rect.height+10)), 5, 5)
        elif on5by5:
            pygame.draw.rect(utils.screen, (64,80,200), utils.centered_rect((395,330),(text_5x5_rect.width+10,text_5x5_rect.height+10)), 5, 5)
            
    elif playing: 
        
        gameBoard.drawGameBoard(utils.screen)

      

        if not p1.won and not p2.won:
    
            if p1.turn:

                gameBoard.draw_cursor(cursor_row,cursor_col,cell_size,utils.screen,(0,0,255))
                

            elif p2.turn:

                gameBoard.draw_cursor(cursor_row,cursor_col,cell_size,utils.screen,(255,0,0))
                
       
        
        gameBoard.draw_Pieces(utils.screen,cell_size)

        
        

        if p1.won:
            utils.screen.blit(win_text_X, win_text_X_rect)
        elif p2.won:
            utils.screen.blit(win_text_O, win_text_O_rect)
        else:
            if gameBoard.turnCount == gameBoard.maxTurns:
        
                for i in range (gameBoard.removeCount):

                    coordinate = gameBoard.MoveQueue.pop(0)
                    gameBoard.setEmpty(coordinate[0],coordinate[1])
                    
                gameBoard.turnCount = gameBoard.maxTurns - gameBoard.removeCount
                
                
                pygame.time.delay(200)

    pygame.display.update()

    if inSettings:
        clock.tick(24)
    else:
        clock.tick(60)
   


