#!/usr/bin/python3

#input_file = "./sample_input_1.txt"
input_file = "./input_1.txt"

"""
Count the number of "squares" defined by `#` signs in a map of trees.
Prediction: Part 2 will generalize to rectangles.
"""

"""
In this case there are a lot of samples.  Build in an array for them.
"""

def map_print(tree_map):
        for row in tree_map:
            print(row)

maps = []
with open(input_file, "r") as data:
    current_map = []
    for line in data:
        row = line.rstrip()
        '''If it's a blank line, we're finished with one map and ready for a
        new one.'''
        if not row:
            maps.append(current_map)
            current_map = []
        else:
            current_map.append(row)

#print(maps)

for m in maps:
    if len(m) < 10:
        map_print(m)

    '''Find Tree Pairs: Any two trees within a row, defined by the row,col indices
    of the first tree and the "width" to the second.
    {'R': row, 'C': col, 'w': width}
    '''
    tree_pairs = []
    for row_i in range(len(m)):
        row=m[row_i]
        for col_j in range(len(row)):
            square=row[col_j]
            if square == '#':
                '''Search the rest of the row.'''
                for match_j in range(col_j+1,len(row)):
                    match_square = row[match_j]
                    if match_square == '#':
                        width = match_j - col_j
                        tree_pair = {'R': row_i, 'C': col_j, 'w': width}
                        tree_pairs.append(tree_pair)

    #print(tree_pairs)
    #print('')

    '''Now scan back through the Tree Pairs, looking for two pairs whose columns 
    align and whose row difference matches the width.'''
    square_pairs = []
    for i,tp in enumerate(tree_pairs):
        '''Remove considered pairs from further consideration.'''
        remaining_pairs = tree_pairs[i + 1:]
        for rp in remaining_pairs:
            if tp['C'] == rp['C']:
                '''Left edge aligns.'''
                if tp['w'] == rp['w']:
                    '''Right edge aligns.'''
                    if (rp['R'] - tp['R']) == tp['w']:
                        '''Height matches width.  It's a square.'''
                        square_pairs.append( (tp, rp) )

    #print(square_pairs)
    print(f"Squares: {len(square_pairs)}")
    print('')
