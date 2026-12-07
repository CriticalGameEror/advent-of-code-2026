from advent_of_code_2026.aoc_lib import get_input_file

def append_a(current, a):
    if current == 0:
        current = a
    else:
        current = int(str(current) + str(a))
    return current

def multiply_a(current, a):
    current *= a
    return current

def divide_a(current, a):
    current //= a
    return current

def replace_a_b(current, a, b):
    return int(str(current).replace(str(a), str(b)))

def to_octal(current):
    return int(oct(current)[2:])

def bksp(current):
    current = str(current)
    if len(current) == 1:
        return 0
    return int(current[:-1])

def decode_button(numb, instruction):
    """Execute the instruction on the given numb and return the answer"""
    if len(instruction[1:-1]) == 1:
        return append_a(numb, int(instruction[1]))
    elif instruction[1] == "*":
        return multiply_a(numb, int(instruction[2:-1]))
    elif instruction[1] == "/":
        return divide_a(numb, int(instruction[2:-1]))
    elif instruction[2:4] == "->":
        return replace_a_b(numb, int(instruction[1]), int(instruction[4]))
    elif instruction[1:-1] == "oct":
        return to_octal(numb)
    else:
        return bksp(numb)

def button_sequence(avaliable_buttons):
    """Perform a DFS to find reachable numbers"""
    unique_numbers = set()
    def dfs(current_number, current_button, depth):
        current_number = decode_button(current_number, current_button)
        unique_numbers.add(current_number)
        if depth == 3:
            # only need to check 3 buttons so stop checking after this depth is reached
            return
        for button in avaliable_buttons:
            dfs(current_number, button, depth+1)
    for starting in avaliable_buttons:
        dfs(0, starting, 1)
    return unique_numbers

raw_input = get_input_file()[0].split(" ")
print(sum(button_sequence(raw_input)))
