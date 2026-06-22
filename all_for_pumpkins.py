import trees_sunflowers
import grass
import carrots
import pumpkins

clear()

size = get_world_size()
wh = size / 2

# -- HAY --------
spawn_drone(grass.run, [0, 0], [size, 2], False)

# -- CARROT -----
spawn_drone(carrots.run, [0, wh], [wh, wh], False)

# -- PUMPKINS ---
spawn_drone(pumpkins.run, [wh, wh], [wh, wh], False)

# -- WOOD -------
trees_sunflowers.run([0, 2], [size, wh - 2], False, True)
