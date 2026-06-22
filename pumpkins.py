# Pumpkins farmer

import moving
import utils


def is_empty_or_dead():
	entity = get_entity_type()
	
	if entity == None or entity == Entities.Dead_Pumpkin:
		return True
		
	return False


def run(start, bounds, autoclear = True):
	x0 = start[0]
	y0 = start[1]
	width = bounds[0]
	height = bounds[1]
	running = True
	found_dead = False
	
	if autoclear:
		clear()
		
	if num_items(Items.Carrot) == 0:
		print("Not enough Carrots!")
		return
		
	moving.move_to(x0, y0)
	
	if running:
		for i in range(width * height):
			if get_ground_type() == Grounds.Grassland:
				till()
				
			moving.snake_next(x0, y0, width, height)
	
	while running:
		found_dead = False
		
		moving.move_to(x0, y0)
		
		for i in range(width * height):
			utils.try_water()
				
			if is_empty_or_dead():
				plant(Entities.Pumpkin)
				found_dead = True
			
			moving.snake_next(x0, y0, width, height)

		if found_dead == False:
			harvest()
		else:
			continue
			
			
if __name__ == "__main__":
	size = get_world_size()
	run([0, 0], [size/2, size/2],True)