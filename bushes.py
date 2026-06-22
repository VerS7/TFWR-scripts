def run(autoclear = True):
	if autoclear:
		clear()
	
	Run = True
	
	if Run:
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if can_harvest():
					harvest()
				till()
				
				move(North)
			move(East)
			
	while True:
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if can_harvest():
					harvest()
				
				if get_water() <= 0.75:
					if num_items(Items.Water) > 0:
						use_item(Items.Water)
						
				plant(Entities.Bush)
				
				move(North)
			move(East)

if __name__ == "__main__":
	run(True)