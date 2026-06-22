# Grass farmer

import moving


def run(start, bounds, autoclear = True):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True
	
	if autoclear:
		clear()

	moving.move_to(x0, y0)

	while running:
		for i in range(width * height):
			if can_harvest():
				harvest()
				
			moving.snake_next(x0, y0, width, height)
			
		moving.move_to(x0, y0)


if __name__ == "__main__":
	size = get_world_size()
	run([0, 0], [size/2, size/2], True)