from data_03 import PROD_INPUT

TEST_INPUT = '''#####
#####
#####
#####
#####'''

INPUT = PROD_INPUT

def process_input(the_input):
    rows = list()
    num_cols = -1
    for row in the_input.strip().splitlines():
        stripped_row = row.strip()
        if num_cols != -1 and len(stripped_row) != num_cols:
            print('error')
            sys.exit(1)
        rows.append(row.strip())
    num_rows = len(rows)
    num_cols = len(rows[0])
    return num_rows, num_cols, rows

num_rows, num_cols, data = process_input(INPUT)

num_squares_p1 = 0
num_squares_p2 = 0
for r in range(num_rows):
    for c in range(num_cols):
        if data[r][c] != '#':
            continue
        for i1 in range(1, num_rows-r):
            for i2 in range(0, num_cols-c):
                if data[r+i1][c+i2] == '#' and \
                   0<=r+i1+i2<num_rows and 0<=c+i2-i1<num_cols and data[r+i1+i2][c+i2-i1] == '#' and \
                   0<=r+i2<num_rows and 0<=c-i1<num_cols and data[r+i2][c-i1] == '#':
                    num_squares_p2 += 1
                    if (i2 == 0):
                        num_squares_p1 += 1

print(f'Prob 1: {num_squares_p1}\nProb 2: {num_squares_p2}')



