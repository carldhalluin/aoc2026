import sys
import copy
from data_09 import PRODUCTION_INPUT

# Loop while number of damaged tracks shrinks
#   Populate corners 7JLF
#   Populate cells having exactly 2 connecting neighbours
#   Populate cells having exactly 2 non-connecting neighbours (border or # or nonconnecting)


# Calculate score


TEST_INPUT1 = '''...#..
......
F...F.
L..7..
......
...#..'''


TEST_INPUT2 = '''F-7
|#|
L-J'''

TEST_INPUT3 = '''..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
'''

INPUT = PRODUCTION_INPUT
#INPUT = TEST_INPUT3

# Make a map of input, with a border around it
NUM_INPUT_ROWS = len(INPUT.strip().splitlines())
NUM_INPUT_COLS = len(INPUT.strip().splitlines()[0].strip())
DATA = list()
DATA.append(['#'] * (NUM_INPUT_COLS + 2))
for line in INPUT.strip().splitlines():
    assert len(line.strip()) == NUM_INPUT_COLS
    l = list()
    l.append('#')
    l.extend(line.strip())
    l.append('#')
    DATA.append(l)
DATA.append(['#'] * (NUM_INPUT_COLS + 2))

def show(data):
    print()
    for row in data[1:-1]:
        print(''.join(row[1:-1]).replace('L','└').replace('J','┘').replace('7','┐').replace('F','┌').replace('-','─').replace('|','│').replace('#',' '))

def analyze_connection(data, rownum, colnum):
    conn_left = data[rownum][colnum-1] in ['-', 'F', 'L']
    no_conn_left = data[rownum][colnum-1] in ['|', 'J', '7', '#']
    conn_right = data[rownum][colnum+1] in ['-', 'J','7']
    no_conn_right = data[rownum][colnum+1] in ['|', 'F', 'L', '#']
    conn_up = data[rownum-1][colnum] in ['|', '7','F']
    no_conn_up = data[rownum-1][colnum] in ['-', 'J', 'L', '#']
    conn_down = data[rownum+1][colnum] in ['|', 'J', 'L']
    no_conn_down = data[rownum+1][colnum] in ['-', '7', 'F', '#']
    return conn_left, no_conn_left, conn_right, no_conn_right, conn_up, no_conn_up, conn_down, no_conn_down

def process(data):
    num_changed = 0
    for rownum in range(1, len(data)-1):
        for colnum in range(1, len(data[0])-1):
            if data[rownum][colnum] != '.':
                continue
            conn_left, no_conn_left, conn_right, no_conn_right, conn_up, no_conn_up, conn_down, no_conn_down = analyze_connection(data, rownum, colnum)

            if no_conn_left:
                if no_conn_up:
                    data[rownum][colnum] = 'F'
                elif no_conn_right:
                    data[rownum][colnum] = '|'
                elif no_conn_down:
                    data[rownum][colnum] = 'L'
            elif no_conn_up:
                if no_conn_right:
                    data[rownum][colnum] = '7'
                elif no_conn_down:
                    data[rownum][colnum] = '-'
            elif no_conn_right:
                if no_conn_down:
                    data[rownum][colnum] = 'J'

            if data[rownum][colnum] != '.':
                num_changed += 1
                continue

            if conn_left:
                if conn_up:
                    data[rownum][colnum] = 'J'
                elif conn_right:
                    data[rownum][colnum] = '-'
                elif conn_down:
                    data[rownum][colnum] = '7'
            elif conn_up:
                if conn_right:
                    data[rownum][colnum] = 'L'
                elif conn_down:
                    data[rownum][colnum] = '|'
            elif conn_right:
                if conn_down:
                    data[rownum][colnum] = 'F'

            if data[rownum][colnum] != '.':
                num_changed += 1
                continue

    return num_changed


def score(data):
    result = 0
    for rownum in range(1, len(data)-1):
        for colnum in range(1, len(data[0])-1):
            value = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}.get(data[rownum][colnum], 0)
            result += value * (1 + (colnum-1)*1000 + (rownum-1))
    return result
            

show(DATA)
while True:
    num_changed = process(DATA)
    if num_changed == 0:
        break
    show(DATA)

print('\npart 1: ', score(DATA))


# Strategy for part 2
# - Find a remaining dot having a conn and a noconn neighbor
#   - For each of the 2 possible shapes
#      - Calculate network until no more change
#      - Calculate length of path starting from the position
#      - If path too short, or path impossible -> mark this shape as invalid for this position; put other shape in this position, calculate through, and restart loop
#      - If path ends in . => cannot conclude
# - If no more such dots
#   - find out if there are any dots left
#   - print result




def calculate_through(data):
    while True:
        num_changed = process(data)
        if num_changed == 0:
            break

def get_possible_symbols(data, rownum, colnum):
    conn_left, no_conn_left, conn_right, no_conn_right, conn_up, no_conn_up, conn_down, no_conn_down = analyze_connection(data, rownum, colnum)
    if conn_left:
        if no_conn_up:
            return '-', '7'
        if no_conn_right:
            return 'J', '7'
        if no_conn_down:
            return 'J','-'
    if conn_up:
        if no_conn_right:
            return 'J', '|'
        if no_conn_down:
            return 'J', 'L'
        if no_conn_left:
            return 'L', '|'
    if conn_right:
        if no_conn_down:
            return '-', 'L'
        if no_conn_left:
            return 'F', 'L'
        if no_conn_up:
            return '-', 'F'
    if conn_down:
        if no_conn_left:
            return '|', 'F'
        if no_conn_up:
            return '7', 'F'
        if no_conn_right:
            return '7', '|'
    # Too many '.' neighbours i.e. not enough conn or no_conn around us.
    return None

LEFT = (0, -1, 'left')
UP = (-1, 0, 'up')
RIGHT = (0, 1, 'right')
DOWN = (1, 0, 'down')

DIRECTIONS = {(UP,    '|'): UP,    (UP,    '7'): LEFT, (UP,    'F'): RIGHT,
              (DOWN,  '|'): DOWN,  (DOWN,  'J'): LEFT, (DOWN,  'L'): RIGHT,
              (LEFT,  '-'): LEFT,  (LEFT,  'L'): UP,   (LEFT,  'F'): DOWN,
              (RIGHT, '-'): RIGHT, (RIGHT, 'J'): UP,   (RIGHT, '7'): DOWN}

def get_pathlen(data, rownum, colnum):
    base_rownum, base_colnum = rownum, colnum
    POSSIBLE_DIRECTIONS = {'J':(UP,LEFT), '|':(UP,DOWN), 'L':(UP,RIGHT),
                           '-':(LEFT,RIGHT), 'F':(DOWN,RIGHT), '7':(LEFT,DOWN)}

    for direction in POSSIBLE_DIRECTIONS[data[rownum][colnum]]:
        # Start from symbol and run in one direction
        pathlen = 0
        while True:
            pathlen += 1
            rownum = rownum + direction[0]
            colnum = colnum + direction[1]
            if rownum == base_rownum and colnum == base_colnum:
                # We've made a full loop
                return pathlen
            if data[rownum][colnum] == '.':
                # We end on a '.' - cannot decide
                break
            direction = DIRECTIONS.get((direction, data[rownum][colnum]), None)
            if direction is None:
                # Impossible path
                return 'ILLEGAL'
        # Through both directions we ended on a '.'
        return 'UNKNOWN'


def get_full_pathlen(data):
    num_boxes = 0
    for rownum in range(1, len(data)-1):
        for colnum in range(1, len(data[0])-1):
            if data[rownum][colnum] == '#':
                num_boxes += 1
    full_pathlen = (len(data)-2) * (len(data[0])-2) - num_boxes
    return full_pathlen

full_pathlen = get_full_pathlen(DATA)
print(f'Solution pathlen should be {full_pathlen}')


dotfound = True
while dotfound:
    dotfound = False
    for rownum in range(1, 1+NUM_INPUT_ROWS):
        for colnum in range(1, 1+NUM_INPUT_COLS):
            if DATA[rownum][colnum] == '.':
                dotfound = True
                symbols = get_possible_symbols(DATA, rownum, colnum)
                if symbols is None:
                    # This is possible if too many . around us. We cannot decide
                    continue

                for s1, s2 in [symbols, symbols[::-1]]:
                    s_data = copy.deepcopy(DATA)
                    s_data[rownum][colnum] = s1
                    calculate_through(s_data)
                    pathlen = get_pathlen(s_data, rownum, colnum)
                    if pathlen != 'UNKNOWN' and (pathlen == 'ILLEGAL' or pathlen < full_pathlen):
                        DATA[rownum][colnum] = s2
                        calculate_through(DATA)
                        continue

show(DATA)
print('\npart 2: ', score(DATA))
