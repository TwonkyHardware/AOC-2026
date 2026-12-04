#!/usr/bin/python3

input_file = "./sample_input_2.txt"
#input_file = "./input_1.txt"

"""
Count the number of "squares" defined by `#` signs in a map of trees.
Prediction: Part 2 will generalize to rectangles.
Update: Well that prediction went to shit

The statement of the problem is entirely unclear about what a "rotated" square is.
For example, I would assume both of these qualify as "rotated" squares:

.#..#.
......
......
#..#..

.#..#.
......
......
..#..#

The corners aren't right angles, but *neither are the examples*, because right
angles of arbitrary orientation aren't defined in this context.  Thus, the
problem is only well-written if it defines what constitutes a "rotated" right
angle, which it isn't and doesn't.  Instead, you have to ferret this information
out from the examples.
This is a poorly-written problem, and I'm a little ticked I wasted the time I
did on it.

Also, it occurred to me later I could have excluded all of the previous "perfect" squares and focused only on the additional "rotated" ones.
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

    '''For Part 2, we have to redefine pairs.  Now, for any UL "point" tree, any 
    other tree on the map might be a match, provided that it is higher in both
    row and column.
    Define Tree Pairs now by the full coordinates of both trees.
    {'L': (i1,j1), 'R': (i2,j2)}
    '''
    tree_pairs = []
    for i,row in enumerate(m):
        for j,col in enumerate(row):
            '''The current square'''
            square = row[j]
            if square == '#':
                '''Search the rest of the map for a match.  Could be the same row,
                but must be a higher column.'''
                for i2 in range(i, len(m)):
                    for j2 in range(j+1, len(row)):
                        match_square = m[i2][j2]
                        if match_square == '#':
                            tree_pairs.append({'L': (i,j), 'R': (i2,j2)})

    print(f"{len(tree_pairs)} Tree Pairs found.")
    if len(tree_pairs) < 0:
        for tp in tree_pairs:
            print(tp)
    #print('')


    """
      Update: Real data has 352350 Tree Pairs.  The following approach
      melts the CPU.  Do not run this, and see part2_B.py.
    """
    '''Now scan back through the Tree Pairs, looking for two pairs that meet
    the following criteria among the four Upper/Lower Right/Left points:

    * "Width": The column delta between UL and UR is the same as that
      between LL and LR
    * "Height": The row delta between UL and UR is the same as that
      between LL and LR
    * "Offset": The row delta between UL and UR is the same magnitude as
      the column delta between LL and UL, but opposite in sign
    * "Squareness": The column delta between UL and UR is the same as
      the row delta between UL and LL
    '''
    square_pairs = []
    for i,upper_pair in enumerate(tree_pairs):
        '''Remove considered pairs from further consideration.'''
        remaining_pairs = tree_pairs[i + 1:]

        '''Upper point parameters'''
        upper_left_row = upper_pair['L'][0]
        upper_left_col = upper_pair['L'][1]
        upper_right_row = upper_pair['R'][0]
        upper_right_col = upper_pair['R'][1]

        upper_col_delta = upper_right_col - upper_left_col
        upper_row_delta = upper_right_row - upper_left_row

        for lower_pair in remaining_pairs:

            '''Lower point parameters'''
            lower_left_row = lower_pair['L'][0]
            lower_left_col = lower_pair['L'][1]
            lower_right_row = lower_pair['R'][0]
            lower_right_col = lower_pair['R'][1]

            lower_col_delta = lower_right_col - lower_left_col
            lower_row_delta = lower_right_row - lower_left_row

            left_col_delta = lower_left_col - upper_left_col
            left_row_delta = lower_left_row - upper_left_row
            
            '''Width check'''
            if upper_col_delta == lower_col_delta:
                '''Height check'''
                if upper_row_delta == lower_row_delta:
                    '''Offset check'''
                    if left_col_delta == -upper_row_delta:
                        '''Permimeter check'''
                        if upper_col_delta == left_row_delta:
                            square_pairs.append( (upper_pair, lower_pair) )

    if len(square_pairs) < 0:
        for sqp in square_pairs:
            print(sqp)

    print(f"Squares: {len(square_pairs)}")
    print('')
