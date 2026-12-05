#!/usr/bin/python3

#input_file = "./sample_input_1.txt"
input_file = "./input_1.txt"

"""
Find all numbers four digits or less that can be reached with any number of a
set of operations.

Sample data: [9] [*9] [/2] [1->9] [oct] [bksp]
Input data: [*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]

Strategy: Multiplicities are unbounded here, so not useful.  Instead, track all
discovered numbers and quit when iteration returns only already-known numbers or
numbers greater than 4 digits.

Very glad to be wrong about the regex.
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

terminus_est = False
to_test = [0]
found = set(to_test)
while not terminus_est:

    '''Pick a number from to_test[]'''
    n = to_test.pop()

    new_numbers = press_buttons(n)
    
    '''Remove numbers greater than 4 digits.'''
    new_numbers = [x for x in new_numbers if x < 10000]

    '''Remove found numbers.'''
    new_numbers = [x for x in new_numbers if x not in found]

    '''We now have new numbers that had not been found, which means they have
    not been tested.
    Add them to the `found{}` set and the `to_test[]` list.
    '''
    to_test += new_numbers
    found.update(new_numbers)

    '''We might be done.'''
    if not to_test:
        terminus_est = True

'''Check the `found{}` set.'''
print(f"{len(found)} reachable numbers found.")
print(f"Sum of reachable numbers: {sum(found)}")
