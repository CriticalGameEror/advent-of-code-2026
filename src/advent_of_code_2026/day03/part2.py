from advent_of_code_2026.aoc_lib import get_input_file

# y grows from 0 -> inf, higher values go down on the grid
# x grows from 0 -> inf, higher values go right on the grid

# search the grid in a clockwise motion for corners, starting from the top-left corner
# load all tree locations into a set and using all points below (but not directly below) and to the right of the top left point, check for valid points

# Store all tree locations
grid = get_input_file()
tree_locations = set() # stored as x,y
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            tree_locations.add((x,y))

# Find valid squares
total_squares = 0
for current_tree in tree_locations:
    for other_tree in tree_locations:
        if other_tree == current_tree:
            continue # skip the current tree
        if other_tree[0] < current_tree[0] or other_tree[1] <= current_tree[1]:
            continue # skip if the tree is behind, directly below or above (only check clockwise)
        # the x and y difference to the potential top-right corner
        x_diff = other_tree[0] - current_tree[0]
        y_diff = other_tree[1] - current_tree[1]
        # check if the bottom two corners are valid with this top-right corner (the x and y distances are flipped for the bottom points)
        if (current_tree[0]-y_diff,current_tree[1]+x_diff) in tree_locations and (other_tree[0]-y_diff,other_tree[1]+x_diff) in tree_locations:
            total_squares += 1

print(f"Part 2: {total_squares}")
