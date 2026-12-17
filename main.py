import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    clock_object_1= pygame.time.Clock()
    dt=0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    asteroids= pygame.sprite.Group()
    shots=pygame.sprite.Group()
    updatable= pygame.sprite.Group()
    drawable= pygame.sprite.Group()
    Player.containers=(updatable, drawable)
    Asteroid.containers=(asteroids,updatable, drawable)
    AsteroidField.containers=(updatable)
    Shot.containers=(shots,updatable,drawable)
    self=AsteroidField()
    player=Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        updatable.update(dt)
        for asteroid in asteroids:
            if player.radius + asteroid.radius>= asteroid.position.distance_to(player.position):
                log_event("player_hit")
                print('Game over!')
                sys.exit()

        for asteroid in asteroids:
           for shot in shots:
              if asteroid.radius + shot.radius >= asteroid.position.distance_to(shot.position):
                  log_event('asteroid_shot')
                  asteroid.split()
                  shot.kill()

        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        fps60=clock_object_1.tick(60)
        dt= fps60/1000
        print(dt)








print(f'Screen width: {SCREEN_WIDTH}')
print(f'Screen height: {SCREEN_HEIGHT}')

if __name__ == "__main__":
    main()
