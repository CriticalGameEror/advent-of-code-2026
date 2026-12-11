from advent_of_code_2026.aoc_lib import get_input_file

def run_instructions(init_value, instructions):
    acc = init_value
    for inst in instructions:
        if len(inst) == 2:
            if inst[1][1] == "<":
                if acc >= int(inst[1][2]):
                    continue
            else:
                if acc <= int(inst[1][2]):
                    continue
        if inst[0][1] == "+":
            acc += int(inst[0][2])
        else:
            acc = int(inst[0][0]) - acc
    return acc

raw_input = get_input_file()
instructions = []
for line in raw_input:
    new_line = line.replace("acc = ", "").split(" if ")
    instructions.append([l.split(" ") for l in new_line])
print(run_instructions(2026, instructions))
