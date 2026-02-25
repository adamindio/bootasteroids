import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
def main():
	print("Starting Asteroids with pygame version: VERSION")
	print("Screen width: 1280 Screen height: 720")
	pygame.init()
	my_timer = pygame.time.Clock()
	dt = 0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		pygame.display.flip()
		dt = my_timer.tick(60) / 1000
if __name__ == "__main__":
    main()
