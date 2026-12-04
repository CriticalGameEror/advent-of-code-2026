"""  
This solution has a logic error, dismiss it
"""

from advent_of_code_2026.aoc_lib import get_input_file

# for each barcode, start checking substrings (the printer instructions) starting from the first 'viable sequence' for it
# a 'viable sequence' is a sequence which encapsulates all but one of the total unique letters in that barcode
# check if repeating the instruction matches the barcode, if it does return it as the minimum length
# in the comparrison, skip checking all '?' entries

def minimum_sequence_length(barcode):
    """Finds the minimum viable sequence for a given barcode"""
    # find the number of unique letters first
    unique_letters = set()
    for letter in barcode:
        if letter == "?":
            continue
        if letter not in unique_letters:
            unique_letters.add(letter)
    if len(unique_letters) == 0 or len(unique_letters) == 1:
        return -1
    # find the minimum viable sequence
    seen_letters = set()
    for i in range(len(barcode)):
        if barcode[i] in unique_letters:
            if barcode[i] not in seen_letters and len(seen_letters) == len(unique_letters)-2:
                return i # a sequence of this length covers all unique letters other than 1
            else:
                seen_letters.add(barcode[i])
    raise ValueError

def instruction_compare(instructions, barcode):
    # make the instructions and barcode the same length
    while len(instructions) < len(barcode):
        instructions += instructions
        instructions = instructions[:len(barcode)]
    # if they directly match
    if instructions == barcode:
        return True
    # compare all items, treating '?' on the barcode only as wildcards
    return all((item[0] == item[1] or item[0] == "?" or item[1] == "?") for item in list(zip(instructions, barcode)))

barcodes = get_input_file()

total_instructions = 0
for barcode in barcodes:
    # Finding the minimum viable sequence
    start_index = minimum_sequence_length(barcode)
    print(barcode)
    if start_index == -1:
        total_instructions += 1
        print(1)
        continue
    for substring_index in range(start_index,len(barcode)):
        if instruction_compare(barcode[:substring_index+1], barcode):
            total_instructions += substring_index+1
            print(substring_index+1)
            break
print(total_instructions)
