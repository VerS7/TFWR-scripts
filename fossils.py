import moving


def run(autoclear = True):
	size = get_world_size()
	running = True
	
	if autoclear:
		clear()
	
	while running:
		moving.move_to(0, 0)
		fossils_cycle(size)
	
		


def fossils_cycle(size):
	change_hat(Hats.Dinosaur_Hat)
	
	while True:
		if not moving.move_to(1, 0):
			break

		while get_pos_y() != size-1 or get_pos_x() != 1:
			if not moving.snake_next(1, 0, size-1, size):
				harvest()
				change_hat(Hats.Straw_Hat)
				return
		
		if not moving.move_to(0, size-1):
			break
		if not moving.move_to(0, 0):
			break 
			
	harvest()
	change_hat(Hats.Straw_Hat)
	return


if __name__ == "__main__":
	set_world_size(32)
	run()
	
	