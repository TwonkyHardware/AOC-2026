#!/usr/bin/python3
import random

#input_file = "./sample_input_2.txt"
input_file = "./input_1.txt"

"""
Count the number of "squares" defined by `#` signs in a map of trees.
Prediction: Part 2 will generalize to rectangles.
Update: Well that prediction went to crap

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

    '''Step through the map, stopping at each tree to see if a square can be
    constructed using it.
    We can take the "point" tree to be either the upper-left square for a true 
    square, or the "top" square for a rotated square.  Searching clockwise from
    this "point" tree, the first match will always be to the right (higher column)  
    and on the same row or down (higher row)

        .#..#.    ..#....    ....#..
        ......    .....#.    .#.....
        ......    .......    .......
        .#..#.    .#.....    .....#.
        ......    ....#..    ..#....

    '''

    '''Horizontal and vertical ranges of the map.'''
    v_range = range(len(m))
    h_range = range(len(m[0]))
    tree_squares = []
    for i1,row in enumerate(m):
        for j1,col in enumerate(row):
            '''The current square'''
            square = row[j1]
            if square == '#':
                '''Search the rest of the map for a match clockwise, as described
                above.'''
                for i2 in range(i1, len(m)):
                    for j2 in range(j1+1, len(row)):
                        '''Look for a matching tree'''
                        if m[i2][j2] == '#':
                            '''If the point tree and this tree form a square,
                            geometry dictates that their horizontal and vertical
                            offsets dictate the locations of the other two trees.
                            Calculate where these trees should be and look for them.
                            '''
                            delta_row = i2 - i1   # >= 0
                            delta_col = j2 - j1   # > 0

                            '''The 3rd trees coordinates will be'''
                            i3 = i2 + delta_col
                            j3 = j2 - delta_row

                            '''Make sure they're on the map.'''
                            on_map_3 = i3 in v_range and j3 in h_range

                            '''Check for tree 3'''
                            if on_map_3 and m[i3][j3] == '#':
                                '''The 4th trees coordinates will be'''
                                i4 = i1 + delta_col
                                j4 = j1 - delta_row

                                '''Make sure they're on the map.'''
                                on_map_4 = i4 in v_range and j4 in h_range

                                '''Check for tree 4'''
                                if on_map_4 and m[i4][j4] == '#':
                                    '''We have a square.'''
                                    tree_squares.append(
                                        [(i1,j1), (i2,j2), (i3,j3), (i4,j4)]
                                    )

    print(f"Squares: {len(tree_squares)}")
    print('')

    # Print a random selection of squares just to check.
    sample = random.sample(tree_squares, 5)
    for s in sample:
        print(s)
    print('')

    """
    First sample output:
    [(56, 42), (68, 63), (80, 42), (77, 21)]     all points are trees
    [(6, 73), (37, 79), (68, 73), (12, 67)]      all points are trees
    [(2, 71), (2, 105), (2, 71), (36, 37)]       shit
    [(94, 39), (109, 57), (124, 39), (112, 21)]
    [(18, 73), (53, 85), (88, 73), (30, 61)]

    Okay, had rows and columns mixed up somewhere.  This is why we check!
    Trying again.

    Second sample output:
    [(81, 54), (90, 91), (127, 82), (118, 45)]     all points are trees
    [(60, 59), (63, 68), (72, 65), (69, 56)]       all points are trees
    [(32, 121), (32, 134), (45, 134), (45, 121)]   all points are trees.  Square!
    [(55, 72), (57, 115), (100, 113), (98, 70)]    all points are trees
    [(96, 80), (96, 108), (124, 108), (124, 80)]   all points are trees.  Square!

    Respective vector subtractions of the above non-regular-square ones
    [(-9, -37), (-37, 9), (9, 37), (37, -9)]       obviously square
    [(-3, 9), (-9, 3), (3, 9), (9, -3)]            obviously square
    [(-2, -43), (-43, 2), (2, 43), (43, -2)]       obviously square

    Can't rule out that I've missed edge cases, but I think that's as good as I can 
    do within reason. Submit.
    """
    
