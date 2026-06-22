import moving

GREED_FACTOR = 2

def till_zone(x0, y0, width, height):
	moving.move_to(x0, y0)
	
	for i in range(width * height):
		if can_harvest():
			harvest()
			
		till()
		
		moving.snake_next(x0, y0, width, height)

def run_greedy(x0, y0, width, height):
	moving.move_to(x0, y0)
	
	for i in range(width * height):
		x = get_pos_x()
		y = get_pos_y()
		
		if can_harvest():
			harvest()
				
		if get_water() <= 0.75:
			if num_items(Items.Water) > 0:
				use_item(Items.Water)
		
		if x % GREED_FACTOR == 0:
			plant(Entities.Tree)
		else:
			plant(Entities.Sunflower)

		moving.snake_next(x0, y0, width, height)
			
	moving.move_to(x0, y0)
	
def run_careful(x0, y0, width, height):
	moving.move_to(x0, y0)
	
	for i in range(width * height):
		x = get_pos_x()
		y = get_pos_y()
		
		if can_harvest():
			harvest()
				
		if get_water() <= 0.75:
			if num_items(Items.Water) > 0:
				use_item(Items.Water)
				
		if x % 2 == 0 and y % 2 == 0:
			plant(Entities.Tree)
		else:
			plant(Entities.Sunflower)

		moving.snake_next(x0, y0, width, height)
			
	moving.move_to(x0, y0)

def run(start, bounds, autoclear = False, greedy = False):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	
	running = True
	
	if autoclear:
		clear()
		
	till_zone(x0, y0, width, height)
	
	while running:
		if greedy:
			run_greedy(x0, y0, width, height)
		else:
			run_careful(x0, y0, width, height)


if __name__ == "__main__":
	size = get_world_size()
	run([0, 0], [size/2 ,size/2], True, True)