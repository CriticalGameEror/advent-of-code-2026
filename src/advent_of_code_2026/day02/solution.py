from advent_of_code_2026.aoc_lib import get_input_file

def traverse_instructions(instructions):
    robot_path = "roygbv"
    position = 0 # starting at r
    total_distance = 0
    for i in instructions:
        target_pos = robot_path.find(i)
        if target_pos > position:
            total_distance += target_pos - position # distance to travel to target position
        elif target_pos < position:
            total_distance += len(robot_path) - position # distance needed to loop back around to 0 (r)
            total_distance += target_pos # then distance to travel to target position
        else:
            total_distance += len(robot_path) # loop back around to the same element
        position = target_pos # go to target position
    return total_distance

instructions_part1 = get_input_file()[0]

# Re-organise the instructions based on distance weights
path_weights = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
instructions_part2 = sorted(instructions_part1, key=lambda item : path_weights[item], reverse=True)

part1_ans = traverse_instructions(instructions_part1)
part2_ans = traverse_instructions(instructions_part2)

print(f"Part 1 answer: {part1_ans}\nPart 2 answer: {part2_ans}")
