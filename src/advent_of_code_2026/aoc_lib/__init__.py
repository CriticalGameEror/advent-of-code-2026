import os
import inspect

def get_input_file():
    dirname = os.path.dirname(inspect.stack()[1].filename) # gets the caller's directory
    filename = os.path.join(dirname, "input.txt")
    with open(filename, encoding="utf-8") as f:
        input_text = f.readlines()
    input_text = [line.strip() for line in input_text] # Remove newline characters
    return input_text
