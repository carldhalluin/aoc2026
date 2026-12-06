import networkx as nx
import math

from data_06 import PRODUCTION_INPUT

TEST_INPUT = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''


test = False

if test:
    print('TEST DATA')
    INPUT = TEST_INPUT
    POS_ID_1 = 11,20
    POS_ID_2 = 10,22
    POS_ID_3 = 12,20
    TARGET_NODE_ID = 7
else:
    print('PRODUCTION DATA')
    INPUT = PRODUCTION_INPUT
    POS_ID_1 = 47,30
    POS_ID_2 = 29,59
    POS_ID_3 = 56,35
    TARGET_NODE_ID = 2026


#### PART 1

G = nx.Graph()
for line in INPUT.splitlines():
    node, targetstr = line.strip().split('-')
    targets = targetstr.split(',')
    for target in targets:
        G.add_edge(int(node), int(target))

ecc = dict(nx.eccentricity(G))
node, dist = min(ecc.items(), key=lambda ecc: ecc[1])
print(f'Part 1 - Node {node} has minimal distance in graph. dist is {dist}')



#### PART 2

def grid_coords(G):
    n = math.isqrt(len(G))
    assert n * n == len(G), "not a full square grid"

    corners = [v for v in G if G.degree(v) == 2]        # the 4 corners
    c0 = corners[0]                                     # becomes (0, 0)
    d0 = nx.single_source_shortest_path_length(G, c0)
    c1 = next(c for c in corners if d0[c] == n - 1)     # a neighbouring corner, becomes (0, n-1)
    d1 = nx.single_source_shortest_path_length(G, c1)

    pos = {}
    for v in G:
        col = (d0[v] - d1[v] + n - 1) // 2
        pos[v] = (d0[v] - col, col)                     # (row, col)
    return pos

pos = grid_coords(G)

# Move grid for ID 1
delta = POS_ID_1[0] - pos[1][0], POS_ID_1[1] - pos[1][1]
for v, p in pos.items():
    pos[v] = p[0]+delta[0], p[1]+delta[1]

# Find a rotation/mirroring to map the coordinates
def noop(x,y):
    return x,y
def rot90(x,y):
    return -y,x
def rot180(x,y):
    return -x,-y
def rot270(x,y):
    return y,-x
def mirrx(x,y):
    return x,-y
def mirry(x,y):
    return -x,y
def mirrd1(x,y):
    return y,x
def mirrd2(x,y):
    return -y,-x

ops = [noop, rot90, rot180, rot270, mirrx, mirry, mirrd1, mirrd2]

INTENDED_RELPOS_ID_2 = POS_ID_2[0]-POS_ID_1[0], POS_ID_2[1]-POS_ID_1[1]
INTENDED_RELPOS_ID_3 = POS_ID_3[0]-POS_ID_1[0], POS_ID_3[1]-POS_ID_1[1]

relpos_id_2 = pos[2][0] - pos[1][0], pos[2][1] - pos[1][1]
relpos_id_3 = pos[3][0] - pos[1][0], pos[3][1] - pos[1][1]
relpos_id_target = pos[TARGET_NODE_ID][0] - pos[1][0], pos[TARGET_NODE_ID][1] - pos[1][1]

for op in ops:
    new_relpos_id_2 = op(*relpos_id_2)
    new_relpos_id_3 = op(*relpos_id_3)
    if new_relpos_id_2 == INTENDED_RELPOS_ID_2 and new_relpos_id_3 == INTENDED_RELPOS_ID_3:
        new_relpos_id_target = op(*relpos_id_target)
        print(f'Part 2 - Node {TARGET_NODE_ID} goes to {POS_ID_1[0] + new_relpos_id_target[0]},{POS_ID_1[1] + new_relpos_id_target[1]}')
