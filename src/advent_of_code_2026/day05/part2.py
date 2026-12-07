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
        result =  append_a(numb, int(instruction[1]))
    elif instruction[1] == "*":
        result =  multiply_a(numb, int(instruction[2:-1]))
    elif instruction[1] == "/":
        result = divide_a(numb, int(instruction[2:-1]))
    elif instruction[2:4] == "->":
        result = replace_a_b(numb, int(instruction[1]), int(instruction[4]))
    elif instruction[1:-1] == "oct":
        result = to_octal(numb)
    else:
        result = bksp(numb)
    # only return the changed number if it is at most 4 digits
    if len(str(result)) <= 4:
        return result
    else:
        return numb

def button_sequence(avaliable_buttons):
    """Performing BFS to find possible combinations"""
    unique_numbers = set()
    queue = [0]
    while len(queue) != 0:
        current_number = queue.pop(0)
        unique_numbers.add(current_number)
        for button in avaliable_buttons:
            result = decode_button(current_number, button)
            if result in unique_numbers:
                # already exausted all possible button combinations for this number, therefore, continue
                continue
            queue.append(result)
    return unique_numbers

raw_input = get_input_file()[0].split(" ")
print(sum(button_sequence(raw_input)))
