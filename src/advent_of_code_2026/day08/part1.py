from advent_of_code_2026.aoc_lib import get_input_file

raw_input = get_input_file()
seed, password_start, password_length = raw_input[0].split(" ")[-1], int(raw_input[1].split(" ")[-1]), int(raw_input[2].split(" ")[-1])

n = 1
seed += seed[0]
while len(seed) < password_start+password_length:
    seed += seed[n*2:n-1:-1]
    n += 1
print(seed[password_start-1:password_start+password_length-1])
