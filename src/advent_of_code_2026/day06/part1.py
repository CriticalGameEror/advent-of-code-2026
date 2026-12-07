from advent_of_code_2026.aoc_lib import get_input_file

# A corner will have 2 connections
# A side will had 3 connections
# An encapsulated will have 4 connections

# BFS and check that all 4 corners are populated at once, which means the starting light is the middle

def bfs(starting_light, grid, corners):
    visited = set(starting_light)
    to_visit = [starting_light]
    order = []
    # loop until BFS queue is empty
    while len(to_visit) > 0:
        current_light = to_visit.pop(0)
        order.append(current_light)
        # get the neighbours of the current light
        neighbours = grid[current_light]
        for light in neighbours:
            if light in visited:
                continue
            visited.add(light)
            to_visit.append(light)
    # the last 4 items of the order (if the starting light is the middle) will be the 4 corners of the grid
    if all((light in corners) for light in order[-4:]):
        return starting_light

instructions = get_input_file()
# Get the connections between lights
grid = {}
for instruction in instructions:
    source, dests = instruction.split("-")
    dests = dests.split(",")
    if source not in grid:
        grid[source] = set()
    for dest in dests:
        grid[source].add(dest)
        if dest not in grid:
            grid[dest] = set()
        grid[dest].add(source)

# Find all corners and encapsulated lights
corners = []
sides = []
encapsulated_lights = []
for item in grid:
    if len(grid[item]) == 2:
        corners.append(item)
    elif len(grid[item]) == 3:
        sides.append(item)
    elif len(grid[item]) == 4:
        encapsulated_lights.append(item)

for light in encapsulated_lights:
    result = bfs(light, grid, corners)
    if result is not None:
        print(f"Middle point: {result}")
        break
