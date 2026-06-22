# Async carrots farmer
import moving
import utils


def harvest_cycle(start, bounds):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True

	moving.move_to(x0, y0)
	
	while running:
		for i in range(width * height):
			if can_harvest():
				harvest()
				
			moving.snake_next(x0, y0, width, height)
		
		moving.move_to(x0, y0)


def water_cycle(start, bounds):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True

	moving.move_to(x0, y0)

	while running:
		for i in range(width * height):
			utils.try_water()
			
			moving.snake_next(x0, y0, width, height)
			
		moving.move_to(x0, y0)
	

def plant_cycle(start, bounds):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True
	
	moving.move_to(x0, y0)
	
	while running:
		for i in range(width * height):
			plant(Entities.Carrot)
		
			moving.snake_next(x0, y0, width, height)
	
		moving.move_to(x0, y0)


def run(start, bounds, autoclear = True):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True
	
	if autoclear:
		clear()
		
	moving.move_to(x0, y0)
	
	for i in range(width * height):
		if get_ground_type() == Grounds.Grassland:
			if can_harvest():
				harvest()
				
			till()
				
		moving.snake_next(x0, y0, width, height)
		
	moving.move_to(x0, y0)
	
	# Run waterer
	spawn_drone(water_cycle, start, bounds)
	# Run planter
	spawn_drone(plant_cycle, start, bounds)
	spawn_drone(plant_cycle, start, bounds)
	# Run harverster
	spawn_drone(harvest_cycle, start, bounds)
	
	# Run self-harvester
	moving.move_to(x0, y0)
	harvest_cycle(start, bounds)


if __name__ == "__main__":
	size = get_world_size()
	run([0, 0], [size, size])
	
	
