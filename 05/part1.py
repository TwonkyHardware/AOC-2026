#!/usr/bin/python3

#input_file = "./sample_input_1.txt"
input_file = "./input_1.txt"

"""
Find all numbers that can be reached with 3 presses of a set of buttons.

Sample data: [9] [*9] [/2] [1->9] [oct] [bksp]
Input data: [*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]

Sample data has 6 buttons for an upper limit of 6+6^2+6^3 = 258 combinations.
Input data has 9 buttons for an upper limit of 9+9^2+9^3 = 819 combinations.

Neither are too many to consider by brute force.

Strategy: Make a function that takes an input number and gives back all numbers 
reachable from that number, then iterate three times.
Simplest approach is to have that function be specific to the button set.  Not
very flexible, and probably what I'll regret in part 2.

Pretty sure part 2 will involve regex and a single function.
"""


def sample_buttons(n):
    """
    Return numbers reachable from input <int> `n` given the following set of buttons:
    [9] [*9] [/2] [1->9] [oct] [bksp]
    """

    reachables = []
    n_string = str(n)

    '[9]'
    reachables.append(int(n_string+'9'))

    '[*9]'
    reachables.append(n*9)

    '[/2]'
    ''' `//` operator rounds down'''
    reachables.append(n//2)

    '[1->9]'
    if '1' in n_string:
        reachables.append(int( n_string.replace('1', '9') ))

    '[oct]'
    reachables.append(int( oct(n).removeprefix('0o') ))

    '[bksp]'
    if n != 0:    
        if len(n_string) == 1: reachables.append(0)
        else:
            reachables.append(int(n_string[:-1]))

    return reachables


def input_buttons(n):
    """
    Return numbers reachable from input <int> `n` given the following set of buttons:
    [*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]
    """

    reachables = []
    n_string = str(n)

    '[*5]'
    reachables.append(n*5)

    '[oct]'
    reachables.append(int( oct(n).removeprefix('0o') ))

    '[7]'
    reachables.append(int(n_string+'7'))

    '[0->9]'
    if '0' in n_string:
        reachables.append(int( n_string.replace('0', '9') ))

    '[bksp]'
    if n != 0:    
        if len(n_string) == 1: reachables.append(0)
        else:
            reachables.append(int(n_string[:-1]))

    '[8]'
    reachables.append(int(n_string+'8'))

    '[1->9]'
    if '1' in n_string:
        reachables.append(int( n_string.replace('1', '9') ))

    '[/3]'
    ''' `//` operator rounds down'''
    reachables.append(n//3)

    '[*6]'
    reachables.append(n*6)

    return reachables


start_value = 0
presses = 3

'''Assign the button-pressing function.'''
#press_buttons = sample_buttons
press_buttons = input_buttons

'''Track the number of ways a given number can be reached.
   {reachable_number: multiplicity} ~> {0: 57, 1: 23, 2: 39, ...}
'''
multiplicities = {start_value: 1}

for n in range(presses):
    input_numbers = list(multiplicities.keys())

    for in_num in input_numbers:
        current_mult = multiplicities[in_num]
        output_numbers = press_buttons(in_num)

        '''Condense output_numbers into a one-round multiplicity.'''
        round_mult = {}
        for out_num in output_numbers:
            if out_num not in round_mult.keys():
                round_mult[out_num] = 1
            else:
                round_mult[out_num] += 1

        '''Update multiplicities.'''
        for k,v in round_mult.items():
            if k not in multiplicities.keys():
                multiplicities[k] = v
            else:
                multiplicities[k] *= v
        
'''Multiplicities now has everything you need.'''
'''Sum the keys.'''
number_space = list(multiplicities.keys())
answer = sum(number_space)
print(f"Sum of reachable numbers: {answer}")
