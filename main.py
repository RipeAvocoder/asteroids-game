import pygame
import sys
from player import Player
from shot import Shot
from asteroidfield import AsteroidField
from score import Score
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    from asteroid import Asteroid  # import AFTER groups are created

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    score = Score()
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

          # Get dt and limit to 60 FPS

        screen.fill("black")
        updatable.update(dt)

        for item in drawable:
          item.draw(screen)

        score.draw(screen)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                print("COLLISION DETECTED!")
                log_event("player_hit")
                print("Game over!")
                score.reset_score(screen)
                sys.exit()


        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    score.update_score(screen)


        pygame.display.flip()

        dt = clock.tick(60) / 1000




if __name__ == "__main__":
    main()
