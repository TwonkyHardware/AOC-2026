#!/usr/bin/python3

#input_file = "./sample_input_2.txt"
input_file = "./input_2.txt"

"""
Given a very long sequence of six symbols and wildcards, find the shortest
sequence of symbols that, when repeated, will match all fixed symbols.

rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r

Real data has 20000 characters.

The minimum instruction length is the number of fixed symbols in the code, presumed to be 6 but might as well check.
The maximum instruction length is the length of the code.

Start with the minimum, N = n_min.  Check every Nth letter for conflicts.  When a
conflict is found, increment N and check again.
"""


# Pull in the input
codeline = None
with open(input_file, "r") as data:

    for line in data:
        codeline = line.rstrip()

print(f"{len(codeline)}-character barcode read.")
print('')

code_data = []
# ~> [{'code': 'o??v???y', 'instruction': {1: 'o', 2: 'y', ... } }, ... ]

'''Starting from part1.py, re-indenting everything is liable to cause more
problems than it solves.  Treat this as a one-element list.
'''
codes = [codeline]
for code in codes:
    #print(f"code: {code}")

    '''Identify the number of fixed symbols.'''
    symbols = set(code)
    fixed_symbols = symbols - {'?'}
    n_min = len(fixed_symbols)
    n_max = len(code)

    '''Easy ones first.'''
    if n_min == 0:
        instruction = {1: 'r'}
        code_data.append(
            {'code': code, 'instruction': instruction }
        )
        #print(f"{code} -> {instruction}")
        #print('')
        continue
    elif n_min == 1:
        instruction = {1: next(iter(fixed_symbols))}
        code_data.append(
            {'code': code, 'instruction': instruction }
        )
        #print(f"{code} -> {instruction}")
        #print('')
        continue

    '''Check potential instruction lengths from n_min to n_max'''
    for n in range(n_min, n_max+1):
        #print(f"Trying n={n}")

        instruction = {}
        # ~> {1: 'r', 2: 'o', ... }

        n_fails = False
        '''For potential instruction length `n`, check every nth letter.'''
        for starting_i in range(0,n):
            j = starting_i
            fixed_symbol = None
            symbols = []
            while not n_fails and j < n_max:  # = len(code)
                '''Record and compare fixed symbols'''
                symbols.append(code[j])
                if code[j] != '?':
                    if not fixed_symbol:
                        fixed_symbol = code[j]
                    else:
                        if code[j] != fixed_symbol:
                            '''This n fails.'''
                            n_fails = True

                '''Increment j if we need to continue.''' 
                j += n

            '''If this `n` has not failed, we have a contender for one 
            instruction slot.'''
            if not fixed_symbol:
                '''If it was all `?`, we can fill in whatever.'''
                instruction[starting_i] = 'r'
            else:
                '''For one repeated symbol, the instruction is that symbol.'''
                instruction[starting_i] = fixed_symbol

        if n_fails: continue
        else:
            '''This `n` seems to work.  Record it.'''
            code_data.append(
                {'code': code, 'instruction': instruction}
            )
            #print(f"{code} -> {instruction}")
            #print('')
            break

"""
Nothing really needed to change from part1.py.  Add it up.
"""
length = 0
code = ''
short = ''
for cd in code_data:
    code = cd['code']
    instruction = cd['instruction']
    short = ''.join(instruction.values())
    i_length = len(instruction.keys())
    #print(f"{code} -> {short} -> {i_length}")
    print(f"{short} -> {i_length}")

    length += i_length

print(f"Total instruction length: {length}")
print('')

"""
Check by breaking the code into blocks and forming a matrix.
Columns should be identifiable as a consistent letter.

The instruction in this case is (tentatively) 1857 characters long.
Have to `M-x toggle-truncate lines` in Emacs to read it left-to-right.
Can't check every line, but from spot checking, it seems legit.  Submit.
Result: success!
"""
lines = [code[i:i + length] for i in range(0, len(code), length)]
print(f" {short}")
divider = '-'*length
print(f" {divider}")
for line in lines:
    print(f" {line}")
print('')
