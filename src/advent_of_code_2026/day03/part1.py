from advent_of_code_2026.aoc_lib import get_input_file

# y grows from 0 -> inf, higher values go down on the grid
# x grows from 0 -> inf, higher values go right on the grid

# search the grid in a clockwise motion for corners, starting from the top-left corner

grid = get_input_file()
total_squares = 0
for y in range(len(grid)):
    for x in range(len(grid[y])):
        # Check if current x could be a corner
        if grid[y][x] != "#":
            continue
        # find all valid top_right_corners from the current x
        top_right_corner_list = [] # possible corners from the current x
        current_pos = x+1 # look beyond the first corner
        while True:
            corner = grid[y].find("#", current_pos)
            if corner == -1:
                break
            top_right_corner_list.append(corner)
            current_pos = corner+1 # look again beyond the found corner
        if len(top_right_corner_list) == 0:
            break # no top-right corners avaliable, go to next y
        for corner in top_right_corner_list:
            side_length = corner - x
            try:
                if grid[y+side_length][x] == "#" and grid[y+side_length][corner] == "#":
                    total_squares += 1
            except IndexError:
                # outside the possible y range
                continue
            
print(f"Part 1: {total_squares}")
