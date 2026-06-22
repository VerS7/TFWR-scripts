def decay_cycle():
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if i % 3 == 0 and j % 3 == 0:
				if num_items(Items.Weird_Substance) == 0:
					continue
					
				use_item(Items.Weird_Substance)
			
			move(North)
		move(East)

def harvest_cycle():
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest():
				harvest()
			
			move(North)
		move(East)

def run(autoclear = True):
	if autoclear:
		clear()

	while True:
		print("[1/2] Decaying...")
		decay_cycle()
		print("[2/2] Harvesting...")
		harvest_cycle()

if __name__ == "__main__":
	run(True)