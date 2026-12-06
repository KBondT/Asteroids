import pygame
from player import Player
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SHOT_RADIUS, PLAYER_SHOOT_SPEED
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
	pygame.init()
	clock = pygame.time.Clock()
	dt = 0.0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	x = SCREEN_WIDTH / 2
	y = SCREEN_HEIGHT / 2

	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable,)
	Shot.containers = (shots, drawable, updatable)

	player = Player(x, y)
	asteroidfield = AsteroidField()

	running = True
	while running:
		log_state()
		dt = clock.tick(60) / 1000
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False

		screen.fill("black")
		updatable.update(dt)
		for asteroid in asteroids:
			if player.collides_with(asteroid):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
		for asteroid in asteroids:
			for shot in shots:
				if shot.collides_with(asteroid):
					log_event("asteroid_shot")
					asteroid.split()
					shot.kill()
		for sprite in drawable:
			sprite.draw(screen)
		pygame.display.flip()

if __name__ == "__main__":
    main()
