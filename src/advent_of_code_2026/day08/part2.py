from advent_of_code_2026.aoc_lib import get_input_file
import math

# Figure out the value of 'n' needed to generate a letter a position 'i' (where our 'i' would be the starting index of the password)
# Then generate the seed such that the seed's length >= the value of 'n' found above, multiplied by 2
# The seed above would then contain the sequence that is used when 'n' generates a letter at position 'i' (the starting index of the password)
# Using this seed and 'other knowledge', we can find the series of letters that would be flipped and appended to the end of the seed that would contain the password

# The 'other knowledge' required is the following:
# - the index of the last character placed in a seed at a specific 'n' value
# - the index of the last character in the password (password_start+password_length-1)
# - the value 'n' required to place a letter at the password start index
#
# Using the above, we can find the index of the last letter in the password by subtracting the 2nd piece of knowledge from the 1nd piece, then adding the 3rd piece
# After this index is found we, can construct the correct password in reverse using knowledge of the password's length



# the letter positions filled by a specific value of n be modeled as a pyramid with layers, first layer length 1, second length 2, third length 3, etc
# each layer contains the index that would be filled in by n
def n_needed(letter_i, first_insert_position):
    """Returns the n needed for the letter at index i to be generated"""
    return math.floor((1 + math.sqrt(8 * (letter_i-first_insert_position)+1)) / 2)

def layer_i(i, first_insert_position):
    """Gets the first and last number in layer i"""
    return first_insert_position + ((i * (i-1)) / 2), (first_insert_position-1) + ((i * (i+1)) / 2)

raw_input = get_input_file()
seed, password_start, password_length = raw_input[0].split(" ")[-1], int(raw_input[1].split(" ")[-1]), int(raw_input[2].split(" ")[-1])
orignal_seed_length = len(seed)
password_start += 100000000000000

seed_length_req = n_needed(password_start+password_length, orignal_seed_length+1)

# when using indexes, n is -1 from the actual n
n = 1
seed += seed[0]
# multiply by 2 becuase its seed[n-1:n*2]
while len(seed) < seed_length_req * 2:
    seed += seed[n*2:n-1:-1]
    n += 1

bounds = layer_i(seed_length_req, orignal_seed_length)
last_password_letter = int(bounds[1]) - (password_start+password_length-1) + seed_length_req
print(seed[last_password_letter+password_length-1:last_password_letter-1:-1])
