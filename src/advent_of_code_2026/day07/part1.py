from advent_of_code_2026.aoc_lib import get_input_file

# We want to utilise a stack to find only the coords that we need
# Find shovel first and add all coordinates that need to be worked out to the stack (using DFS)

def find_coords_from(origin, offset):
    coords_x = int(origin[0])+int(offset[0])
    coords_y = int(origin[1])+int(offset[1])
    return [str(coords_x), str(coords_y)]

def in_between(coords1, coords2):
    coords_x = (int(coords1[0])+int(coords2[0])) // 2
    coords_y = (int(coords1[1])+int(coords2[1])) // 2
    return [str(coords_x), str(coords_y)]

def find_coords(target, locations):
    """Finds the coords of a given location"""
    coordinates = {}

    def dfs(target):
        current_location = locations[target]
        if current_location[0] == "is_at":
            coordinates[target] = current_location[1]
        elif current_location[0] == "is_from":
            if current_location[1] not in coordinates:
                dfs(current_location[1]) # get the location of this coordinate
            coordinates[target] = find_coords_from(coordinates[current_location[1]], current_location[2])
        elif current_location[0] == "between":
            # populate the two coords if they aren't there
            if current_location[1] not in coordinates:
                dfs(current_location[1])
            if current_location[2] not in coordinates:
                dfs(current_location[2])
            coordinates[target] = in_between(coordinates[current_location[1]], coordinates[current_location[2]])

    dfs(target)
    return coordinates[target]

raw_input = get_input_file()
locations = {}
for line in raw_input:
    line = line.split(" ")
    if line[1:3] == ["is", "at"]:
        locations[line[0]] = ("is_at", line[-1].split(","))
    elif line[1] == "is" and line[-2] == "from":
        locations[line[0]] = ("is_from", line[-1], line[2].split(","))
    elif line[2] == "between":
        locations[line[0]] = ("between", line[-3], line[-1])
        
print(f"Shovel Coords: {",".join(find_coords("SHOVEL", locations))}")
