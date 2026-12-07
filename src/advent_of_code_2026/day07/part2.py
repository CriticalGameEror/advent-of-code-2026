from advent_of_code_2026.aoc_lib import get_input_file
from enum import Enum
import numpy

# The problem can be broken down into linear algebra
# To solve linear algebra, you put the cohefficients into a matrix A, the unknowns into vector x and the RHS of the equation into vector b (Ax = B)

# "is at": A = coords
# "is from": B = A + (dx, dy), (dx, dy) = B - A, B - A = d (if you treat d as coords)
# "difference": A = (B + C) / 2, 2A = B + C, 2A - B - C = 0

# we just need to structure matrix A and vector B for numpy to return the vector 'x'

class connection_type(Enum):
   IS_AT = 1
   IS_FROM = 2
   BETWEEN = 3

# Populate all mentioned nodes
raw_input = get_input_file()
equations = []
variables = set() # determines the order of matrix A (in Ax = B)

for line in raw_input:
    line = line.split(" ")
    variables.add(line[0])
    if line[1] == "is" and line[2] == "at":
        # is_at
        coord = line[-1].split(",")
        coord = (int(coord[0]), int(coord[1]))
        equations.append((connection_type.IS_AT, line[0], coord))
    elif line[1] == "is" and line[-2] == "from":
        # is_from
        offset = line[2].split(",")
        offset = (int(offset[0]), int(offset[1]))
        equations.append((connection_type.IS_FROM, line[-1], line[0], offset))
        variables.add(line[-1])
    elif line[2] == "between":
        # between
        equations.append((connection_type.BETWEEN, line[0], line[-3], line[-1]))
        variables.add(line[-3])
        variables.add(line[-1])

variables = list(variables)
A_matrix = numpy.empty((0, len(variables)), dtype=float)
B_vector = numpy.empty((0, 2), dtype=float)

# this puts the equations into a the matrix and vector format needed to perform a linear matrix equation
for equation in equations:
    new_row = []
    if equation[0] == connection_type.IS_AT:
        for v in variables:
            if v == equation[1]:
                new_row.append(1)
            else:
                new_row.append(0)
        A_matrix= numpy.vstack([A_matrix, new_row])
        B_vector = numpy.vstack([B_vector, [equation[2][0], equation[2][1]]])
    elif equation[0] == connection_type.IS_FROM:
        for v in variables:
            if v == equation[1]:
                new_row.append(-1)
            elif v == equation[2]:
                new_row.append(1)
            else:
                new_row.append(0)
        A_matrix= numpy.vstack([A_matrix, new_row])
        B_vector = numpy.vstack([B_vector, [equation[3][0], equation[3][1]]])
    else:
        for v in variables:
            if v == equation[1]:
                new_row.append(2)
            elif v == equation[2] or v == equation[3]:
                new_row.append(-1)
            else:
                new_row.append(0)
        A_matrix= numpy.vstack([A_matrix, new_row])
        B_vector = numpy.vstack([B_vector, [0, 0]])

x, *_ = numpy.linalg.lstsq(A_matrix, B_vector)
print(x[variables.index("X")])
