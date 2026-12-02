#!/usr/bin/python3

#input_file = None
input_file = "./input_1.txt"

"""
Calculate the distance traveled by a robot along a repeating sequence

  {roygbv}{roygbv}...

when its program can be rearranged for maximum distance.
"""

"""
Strategy
Consider the program a "pool" of steps and count off steps from the available pool.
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
    #program = "rybryb"
    #program = "vrvbvg"
    #program = "groovyyoyo"
    program = "roygbvroygbvroygbv"

'''Make a map of ranked choices for the next step given the current step.
If the robot is currently at `key`, it'll want to go to the first available
element of `value`.'''
step_choices = {'r':'rvbgyo',
                'o':'orvbgy',
                'y':'yorvbg',
                'g':'gyorvb',
                'b':'bgyorv',
                'v':'vbgyor'}

'''Similar to Day 1, get the frequencies with which each color appears in the program.'''
color_counts = {}
for clr in program:
    if clr not in color_counts.keys():
        color_counts[clr] = 1
    else:
        color_counts[clr] += 1
print(f"Color frequencies in program: {color_counts}")

'''Don't iterate through the given program, since we'll be rearranging it on the
fly.  Instead, just count steps of each color and quit when there are no more
steps remaining.'''
steps_remaining = len(program)
new_program = ''
length = 0
current_step = 'r'
while steps_remaining:
    ranked_ideals = step_choices[current_step]
    for step in ranked_ideals:
        if step in color_counts.keys() and color_counts[step] > 0:
            new_program = f"{new_program}{step}"
            color_counts[step] -= 1
            length += step_length(current_step, step)
            current_step = step
            break

    '''Check to see if we have exhausted the program.'''
    steps_remaining = sum( list( color_counts.values() ) )

#print(color_counts)
#print(new_program)
print(length)
