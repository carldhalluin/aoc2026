import sympy as sp
import sys
from data_07 import PRODUCTION_INPUT

TEST_INPUT = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''

INPUT = PRODUCTION_INPUT
#INPUT = TEST_INPUT

num_cols = len(INPUT.strip().splitlines())
EQS = list()
Bx = list() 
By = list()

# Map node to number of the unknown
class ColMapper:
    def __init__(self):
        self.node_to_col = dict()
        self.col_to_node = dict()
        self.nextcol = 0
    def get(self, node):
        if node not in self.node_to_col:
            self.node_to_col[node] = self.nextcol
            self.col_to_node[self.nextcol] = node
            self.nextcol += 1
        return self.node_to_col[node]

colmapper = ColMapper()

# Make a system of equations. For now keep equations sparse
for line in INPUT.strip().splitlines():
    line = line.strip()
    if ' is at ' in line:
        node, coords = line.split(' is at ')
        x, y = [int(c) for c in coords.split(',')]
        col_node = colmapper.get(node)
        l = [(col_node, 1)]
        EQS.append(l)
        Bx.append(x)
        By.append(y) 
    elif ' is ' in line and ' from ' in line:
        node, remainder = line.split(' is ')
        coords, tgt_node = remainder.split(' from ')
        deltax, deltay = [int(c) for c in coords.split(',')]
        col_node = colmapper.get(node)
        col_tgt_node = colmapper.get(tgt_node)
        l = [(col_tgt_node, -1), (col_node, 1)]
        EQS.append(l)
        Bx.append(deltax)
        By.append(deltay)
    elif ' is between ' in line:
        node, remainder = line.split(' is between ')
        tgt_node_1, tgt_node_2 = remainder.split(' and ')
        col_node = colmapper.get(node)
        col_tgt_node_1 = colmapper.get(tgt_node_1)
        col_tgt_node_2 = colmapper.get(tgt_node_2)
        l = [(col_node, 2), (col_tgt_node_1, -1), (col_tgt_node_2, -1)]
        EQS.append(l)
        Bx.append(0)
        By.append(0)
    else:
        print('error')
        sys.exit(1)

# Now make a real matrix of equations and right hand sides
num_unknowns = colmapper.nextcol
print(f'num unknowns = {num_unknowns}')
A = list()
for eq in EQS:
    l = [0] * num_unknowns
    for col, value in eq:
        l[col] = value
    A.append(l)
A = sp.Matrix(A)
B = sp.Matrix([Bx, By]).transpose()

# Solve equation
sol, params = A.gauss_jordan_solve(B)

def get_result(node):
    return ','.join([str(x) for x in tuple(sol.row(colmapper.node_to_col[node]))])

for node in 'SHOVEL', 'X':
    print(f'{node} is at {get_result(node)}')

