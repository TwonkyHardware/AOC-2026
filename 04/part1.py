#!/usr/bin/python3

#input_file = "./sample_input_1.txt"
input_file = "./input_1.txt"

"""
Given a sequence of six symbols of unknown length and potential wildcards, find
the shortest sequence of symbols that, when repeated, will match all fixed symbols.

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

Real data has 3999 codes.

The minimum instruction length is the number of fixed symbols in the code.
The maximum instruction length is the length of the code.

Start with the minimum, N = n_min.  Note that for N=0 or N=1, the shortest 
instruction is 1.  Past that, check every Nth letter for conflicts.  When a
conflict is found, increment N and check again.  When the maximum is exceeded,
N > n_max, raise an error.
"""


# Pull in the input
codes = []
with open(input_file, "r") as data:

    for line in data:
        code = line.rstrip()
        if code: codes.append(code)

print(f"{len(codes)} barcodes read.")
print('')

code_data = []
# ~> [{'code': 'o??v???y', 'instruction': {1: 'o', 2: 'y', ... } }, ... ]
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
Spot-checking code_data[] at this point reveals no errors I can find.
Add it up.
"""
length = 0
for cd in code_data:
    code = cd['code']
    instruction = cd['instruction']
    short = ''.join(instruction.values())
    i_length = len(instruction.keys())
    #print(f"{code} -> {short} -> {i_length}")

    length += i_length

print(f"Total instruction length: {length}")
