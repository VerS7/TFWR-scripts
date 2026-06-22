# Utilities


def try_water(threshold = 0.75):
	if get_water() <= threshold:
		if num_items(Items.Water) > 0:
			return use_item(Items.Water)

	return False


def array_sort(arr):
	if len(arr) <= 1:
		return arr
	
	pivot = arr[len(arr) // 2]
	left = []
	middle = []
	right = []
	
	for x in arr:
		if x < pivot:
			left.append(x)
		elif x == pivot:
			middle.append(x)
		else:
			right.append(x)
	
	sorted_left = array_sort(left)
	sorted_right = array_sort(right)
	
	result = []
	for x in sorted_left:
		result.append(x)
	for x in middle:
		result.append(x)
	for x in sorted_right:
		result.append(x)
	
	return result