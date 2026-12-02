import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.helpers import read_numbers


def solve_part_one():
    numbers = read_numbers("input.txt")
    number_map = {}
    for n in numbers:
        number_map[n] = number_map.get(n, 0) + 1


    top_3 = sorted(number_map, key=number_map.get , reverse=True)[:3]

    print(top_3)

    ans = top_3[0] * top_3[1] * top_3[2]

    print(ans)

def solve_part_two():
    numbers = read_numbers("input.txt")
    number_map = {}
    for n in numbers:
        number_map[n] = number_map.get(n, 0) + 1


    top_3 = sorted(number_map, key=number_map.get , reverse=False)[:3]

    print(top_3)

    ans = top_3[0] * top_3[1] * top_3[2]

    print(ans)
