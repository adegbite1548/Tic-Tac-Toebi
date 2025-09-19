import pygame

def centered_rect(center,size):

    rect = pygame.Rect((0, 0), size)
    rect.center = center
    return rect

screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width,screen_height))

