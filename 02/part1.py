#!/usr/bin/python3

#input_file = None
input_file = "./input_1.txt"

"""
Calculate the distance traveled by a robot along a repeating sequence

  {roygbv}{roygbv}...

"""

"""
Strategy
At every step, we need consider only two segments {roygbv}{roygbv} and calculate the distance added when moving from the first to the second.
"""

def step_length(c1, c2):
    """
    A function to calculate the length of a step from one {roygbv} segment
    to the next.
    
    c1 is the current color marker.
    c2 is the next color marker.
    """

    '''Index everything in the two-segement sequence 0-11 and map colors to the
    indices.'''
    legend = "roygbv"
    index1 = legend.index(c1)
    index2 = legend.index(c2)
    if index2 <= index1:
        '''If the next color is in the next segment instead of the first,'''
        index2 = index2 + 6

    return index2-index1


if input_file:
    with open(input_file, "r") as data:
        for line in data:
            program = line.rstrip()
            if program:
                break

else:    
    #program = "obbvb"
    #program = "roygbv"
    #program = "vbgyor"
    program = "vvvvvv"

'''Remeber to include the starting point'''
program = f"r{program}"

'''Add up the lengths.'''
length = 0
steps = 0
for i in range(len(program)-1):
    length += step_length(program[i], program[i+1])
    steps += 1
    
'''Include number of steps and average step in output for sanity checks.'''
print(f"Total steps taken: {steps}")
print(f"Total path length: {length}")
print(f"Average step length: {length/steps}")
