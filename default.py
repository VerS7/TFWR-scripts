import woods
import grass
import carrots
import pumpkins

clear()

size = get_world_size()
wh = size/2

# -- HAY --------
spawn_drone(grass.run, [wh, 0], [wh, wh], False)

# -- CARROT -----
spawn_drone(carrots.run, [0, wh], [wh, wh], False)

# -- PUMPKINS ---
spawn_drone(pumpkins.run, [wh, wh], [wh, wh], False)

# -- WOOD ------- (INITIAL)
woods.run([0, 0], [wh, wh], False, True)




		

