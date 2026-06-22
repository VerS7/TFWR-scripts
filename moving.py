def snake_next(x0, y0, width, height):
	x = get_pos_x()
	y = get_pos_y()
	
	max_x = x0 + width - 1
	max_y = y0 + height - 1
	
	row = y - y0
	
	if row % 2 == 0:  
		if x < max_x:
			return move(East)
		elif y < max_y:
			return move(North)
	else:  
		if x > x0:
			return move(West)
		elif y < max_y:
			return move(North)


def move_to(x, y):
	while get_pos_x() != x or get_pos_y() != y:
		if get_pos_x() != x:
			if get_pos_x() < x:
				if not move(East):
					return False
			else:
				if not move(West):
					return False

		if get_pos_y() != y:
			if get_pos_y() < y:
				if not move(North):
					return False
			else:
				if not move(South):
					return False
	
	return True


def move_to_start():
	move_to(0, 0)
