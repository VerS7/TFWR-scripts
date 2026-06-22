import moving

DIRECTIONS = [South, East, North, West]
OPPOSITE = {
	North: South,
	South: North,
	East: West,
	West: East
}
DELTA = {
	North: (-1, 0),
	South: (1, 0),
	East: (0, 1),
	West: (0, -1)
}

def init():
	moving.move_to(0, 0)
	
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	
	if get_ground_type() == Grounds.Grassland:
		till()
	
	plant(Entities.Bush)
	
	if num_items(Items.Weird_Substance) < substance:
		print("Not enough Weird Substance!")
		return
	
	while get_entity_type() == Entities.Bush:
		use_item(Items.Weird_Substance, substance)

def solve():
	x = get_pos_x()
	y = get_pos_y()
	
	visited = set()
	visited.add((x, y))
	
	def dfs(x, y, prev_dir):
		if get_entity_type() == Entities.Treasure:
			return True
		
		for direction in DIRECTIONS:
			if prev_dir and direction == OPPOSITE[prev_dir]:
				continue
				
			if can_move(direction):
				move(direction)
				dx, dy = DELTA[direction]
				nx, ny = x + dx, y + dy
				
				if (nx, ny) not in visited:
					visited.add((nx, ny))
					if dfs(nx, ny, direction):
						return True
				
				move(OPPOSITE[direction])
		
		return False
	
	return dfs(x, y, None)

def run(autoclear = True):
	running = True
	
	if autoclear:
		clear()
	
	while running:
		init()
	
		if solve():
			harvest()
		else:
			print("Something went wrong!")
			return

if __name__ == "__main__":
	run()