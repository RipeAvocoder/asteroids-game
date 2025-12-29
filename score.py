import pygame
from constants import SCREEN_WIDTH

class Score():
    def __init__(self):
        self.score = 0
        self.score_increment = 10

    def draw(self, screen):
        score_font = pygame.font.SysFont("Verdana", 20)
        score_text = score_font.render(str(self.score), True, (255, 255, 255))
        centre_score = score_text.get_rect(center=(SCREEN_WIDTH / 2, 35))
        screen.blit(score_text, centre_score)
        print(score_text)
        pygame.display.update()

    def update_score(self, screen):
        self.score += self.score_increment
        self.draw(screen)

    def reset_score(self, screen):
        self.score = 0
        self.draw(screen)

