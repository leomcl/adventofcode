import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.helpers import read_grid


def is_valid(barcode, k):
    for col in range(k):
        column = barcode[col::k]

        colurs = set(column) - {'?'}

        if len(colurs) > 1:
            return False

    return True


def get_cost(barcode):
    is_barcode_valid = False
    k = 0
    while (not is_barcode_valid):
        k += 1
        is_barcode_valid = is_valid(barcode, k)

    print(barcode, k)
    return k


def get_total_cost(barcodes):
    total_cost = 0

    for b in barcodes:
        total_cost += get_cost(b)


    return total_cost


barcodes = read_grid('/Users/leo.mclaughlin/code/advent-of-code/inputs/2026/day04.txt')

print(barcodes)

flat = [i for sl in barcodes for i in sl]
print(flat)

print(get_cost(flat))

