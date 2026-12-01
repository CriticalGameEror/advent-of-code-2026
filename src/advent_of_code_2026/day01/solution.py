from advent_of_code_2026.aoc_lib import get_input_file

raw_input = get_input_file()

tracker = {}
for crate_id in raw_input:
    crate_id = int(crate_id)
    if crate_id not in tracker:
        tracker[crate_id] = 1
    else:
        tracker[crate_id] += 1
ordered_tracker = sorted(tracker.items(), key=lambda item: item[1], reverse=True)
print(f"Part 1: {ordered_tracker[0][0] * ordered_tracker[1][0] * ordered_tracker[2][0]}")
print(f"Part 2: {ordered_tracker[-1][0] * ordered_tracker[-2][0] * ordered_tracker[-3][0]}")
