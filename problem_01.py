
from collections import defaultdict
from data_01 import TEST_INPUT, PROD_INPUT

THE_INPUT = TEST_INPUT
THE_INPUT = PROD_INPUT

counters = defaultdict(lambda:0)
for line in THE_INPUT.strip().splitlines():
    counters[int(line.strip())] += 1

l = [(value, key) for (key, value) in counters.items()]

result = sorted(l, reverse=True)

print(result[0][1] * result[1][1] * result[2][1])
print(result[-1][1] * result[-2][1] * result[-3][1])

