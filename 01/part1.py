#!/usr/bin/python3

#input_file = "./sample_input_1.txt"
input_file = "./input_1.txt"

"""
Find the three most common IDs in the data.
The expected trap is that there won't be 3 that are clearly defined as "most common."
Consider
A: 10
B: 9
C: 8
D: 8
"""

"""
Manual check of challenge input 1
Lines where the crate ID 530 appears: 196,  214, 1055, 1419, 1632, 1804, 1935
Lines where the crate ID 575 appears: 178,  321,  837,  917,  938, 1889
Lines where the crate ID 425 appears: 909, 1266, 1746, 1754, 1911, 1940
LOTS of 5's.
"""

# Pull in the input
crate_ids = []
with open(input_file, "r") as data:

    for line in data:
        crate_id = line.rstrip()
        crate_ids.append(crate_id)

print(f"{len(crate_ids)} crate IDs read.")

'''Count up the frequency of each crate ID as an {ID:freq, ...} dict.'''
id_counts = {}
for c_id in crate_ids:
    if c_id not in id_counts.keys():
        id_counts[c_id] = 1
    else:
        id_counts[c_id] += 1

#print(id_counts)
# ~> {'57': 6, '55': 1, '76': 4, '78': 3, '45': 2, '43': 5}
print(f"{len(id_counts.keys())} unique crate IDs found.")

'''Sort the frequencies from highest to lowest.'''
freq_set = set( id_counts.values() )
freqs = [f for f in freq_set]
freqs.sort(reverse=True)
#print(freqs)
# ~> [6, 5, 4, 3, 2, 1]
print(f"{len(freqs)} frequencies found")

'''Starting from the most common, add up crates.  Hope we have a clear 3.'''
top_crates = []
for f in freqs:
    for crate_id, freq in id_counts.items():
        if freq == f:
            top_crates.append( (crate_id,f) )

    '''Check the number of crates.'''
    if len(top_crates) > 2: break

print(f"Most common crate IDs: {top_crates}")

'''Alert if something is wrong.'''
if len(top_crates) > 3:
    print(f"WARNING: More than 3 crates share the top 3 frequencies.")

'''Calculate the solution key.'''
solution_key = 1
for tc in top_crates:
    solution_key *= int(tc[0])

print(f"Solution Key: {solution_key}")
