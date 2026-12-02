import sys

from data_02 import PROD_INPUT


WAYPOINTS = 'roygbv'


def get_delta(l1, l2):
    return (WAYPOINTS.find(l2) - WAYPOINTS.find(l1) - 1 + 6) % 6 + 1

def process_part1(path):
    last_waypoint = 'r'
    path_len = 0
    for new_waypoint in path:
        path_len += get_delta(last_waypoint, new_waypoint)
        last_waypoint = new_waypoint
    return path_len

print('Part 1 test\n')
for path in 'roygbv', 'vbgyor', 'vvvvvv':
    print(path, process_part1(path))

print(f'\n\nPart 1 Production\n\nTotal: {process_part1(PROD_INPUT)}')


def process_part2(path):
    total = 0
    last_waypoint = 'r'
    for new_waypoint in 'r' + ''.join(reversed(WAYPOINTS[1:])):
        count = path.count(new_waypoint)
        if count > 0:
            total += get_delta(last_waypoint, new_waypoint)
            total += 6 * (count-1)
            last_waypoint = new_waypoint
    return total

print('\n\nPart 2 test\n')
for path in 'vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv':
    print(path, process_part2(path))

print(f'\n\nPart 2 Production\n\nTotal: {process_part2(PROD_INPUT)}')
