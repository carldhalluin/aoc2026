import sys

from data_04 import PRODUCTION_INPUT

TEST_INPUT = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''

def solve(data_input):
    for mal_len in range(1, len(data_input)+1):
        mal = [None] * mal_len
        success = True
        for i, item in enumerate(data_input):
            if item == '?':
                continue
            if mal[i % mal_len] is None:
                mal[i % mal_len] = item
                continue
            if mal[i % mal_len] != item:
                success = False
                break
        if success:
            return mal
    # Should never get here
    print('ERROR NO MAL FOUND')
    sys.exit(1)

INPUT = TEST_INPUT
INPUT = PRODUCTION_INPUT

total = 0
for line in INPUT.splitlines():
    mal = solve(line.strip())
    total += len(mal)
    print(f'{line.strip()} -> {mal} -> {len(mal)}')
print(f'Total: {total}')



INPUT = '''rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'''
mal = solve(INPUT.strip())
total += len(mal)
print(f'{line.strip()} -> {mal} -> {len(mal)}')


INPUT = ''.join(PRODUCTION_INPUT.splitlines())
mal = solve(INPUT.strip())
total += len(mal)
print(f'{line.strip()} -> {mal} -> {len(mal)}')
