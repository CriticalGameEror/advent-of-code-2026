from advent_of_code_2026.aoc_lib import get_input_file

# Minimum length of the instruction sequence will be the total number of unique letters
# Using this as a base sequence, check all other chunks in the barcode
# Overlap the chunks and check if letters overlap, if they do, then the pattern is not correct
# If a letter in the instruction chunk overlaps with a '?' in one of the BARCODE chunks, then replace it with that letter and use it to check future chunks

def starting_sequence_length(barcode):
    """Finds the minimum instruction sequence length for a given barcode"""
    unique_letters = set()
    for letter in barcode:
        if letter == "?":
            continue
        if letter not in unique_letters:
            unique_letters.add(letter)
    return len(unique_letters)

def split_into_chunks(barcode, length):
    return [barcode[i:i + length] for i in range(0, len(barcode), length)]

def check_chunks(instructions, chunk):
    """Compares two chunks. Returns if they are incompatible or the instruction chunk if they are compatible"""
    instructions = list(instructions)
    combined = list(zip(instructions, chunk))
    for i in range(len(combined)):
       # overlapping letters, instruction is incorrect
        if combined[i][0] != combined[i][1] and combined[i][0] != "?" and combined[i][1] != "?":
            return False
        # replaces unknown instruction letter with the known barcode letter
        elif combined[i][0] != combined[i][1] and combined[i][0] == "?" and combined[i][1] != "?":
            instructions[i] = combined[i][1]
        # otherwise letters are equal or barcode character is a ? -> continue loop
    return "".join(instructions)

def find_shortest_instruction(barcodes):
    total_instructions = 0
    for barcode in barcodes:
        starting_length = starting_sequence_length(barcode)
        # Only need one instruction for these lengths
        if starting_length == 0 or starting_length == 1:
            total_instructions += 1
            continue
        for i in range(starting_length,len(barcode)+1):
            chunks = split_into_chunks(barcode, i)
            instruction_chunk = chunks[0]
            other_chunks = chunks[1:]
            for chunk in other_chunks:
                result = check_chunks(instruction_chunk, chunk)
                if result == False:
                    # incompatible -> get a new starting instruction chunk
                    break
                instruction_chunk = result
            else:
                # this runs only if the instruction chunk didn't cause any errors
                total_instructions += i
                break
    return total_instructions

raw_input = get_input_file()
print(f"Part 1: {find_shortest_instruction(raw_input)}")
print(f"Part 2: {find_shortest_instruction(["".join(raw_input)])}")
