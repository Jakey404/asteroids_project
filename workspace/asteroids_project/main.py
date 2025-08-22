import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
	print("Starting Asteroids!")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")


	pygame.init()


	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	updatables = pygame.sprite.Group()
	drawables = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatables, drawables)
	Asteroid.containers = (asteroids, updatables, drawables)
	AsteroidField.containers = (updatables,)
	Shot.containers = (shots, updatables, drawables)

	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT /2)
	field = AsteroidField()
	running = True
	clock = pygame.time.Clock()
	dt = 0

	while running:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return

		updatables.update(dt)

		for rock in asteroids:
			if rock.collides_with(player):
				print("Game over!")
				pygame.quit()
				raise SystemExit

		for asteroid in asteroids:
			for shot in shots:
				if asteroid.collides_with(shot):
					shot.kill()
					asteroid.split(asteroids, updatables, drawables)

		screen.fill("black")
		for obj in drawables:
			obj.draw(screen)
		pygame.display.flip()

		dt = clock.tick(60) / 1000

	pygame.quit()

if __name__ == "__main__":
    main()
