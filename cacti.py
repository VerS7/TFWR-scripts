# Cacti farmer

import moving
import utils

def till_cycle(start, bounds):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	
	for i in range(width * height):
		if get_ground_type() == Grounds.Grassland:
			till()
			
		moving.snake_next(x0, y0, width, height)

def plant_cycle(start, bounds):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	
	for i in range(width * height):
		utils.try_water()
		plant(Entities.Cactus)
			
		moving.snake_next(x0, y0, width, height)

def run(start, bounds, autoclear = True):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True
	
	if autoclear:
		clear()
	
	moving.move_to(x0, y0)
	till_cycle()
	
	moving.move_to(x0, y0)
	plant_cycle()
	
	moving.move_to(x0, y0)
	sort_cycle()


if __name__ == "__main__":
	size = get_world_size()
	run((0, 0), (6, 2), True)