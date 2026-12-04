from itertools import combinations
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.helpers import read_grid

# part 1
# bit more of a brute froce appraoch checking distance ect
def find_squares(grid):
    squares = 0

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '#':
                row_distances = search_row(c, grid[r])
                col_distances = search_row(r, column_to_array(c, grid))

                # Distances that exist in both the row and column
                common_distances = set(row_distances) & set(col_distances)

                for d in common_distances:
                    # Check the 4th corner (bottom-right)
                    if grid[r + d][c + d] == '#':
                        squares += 1


    return squares

def column_to_array(column_number, grid):
    return [row[column_number] for row in grid if column_number < len(row)]

# takes postion and returns array of distance from pos of found hash tags
def search_row(start_index, line):
    found_hashtags = []

    # start_index + 1 skips the '#' at the current position itself
    for i in range(start_index + 1, len(line)):
        if line[i] == '#':
            distance = i - start_index
            found_hashtags.append(distance)

    return found_hashtags



# this got me thinking is there something common betweenn cordiantes 
# that makes them a sqaure, then i tried to figure out how you can 
# take 4 coridatnes and tell if thats a sqaure (inlcuding the rotated ones)
#
# so using a bit of pythatgorus i came up with the forumla:
# distace betweenn two points = square root of -> (x_2 - x_1)^2 + (y_2 - y_1)^2
# actually do we need to sqaure root this at all because sqare root of same number will always be same
# and we just care they are the same dont we... is there nay thing esle like that i can do in taht formula ???
#
def find_distance(p1, p2):
    return (p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2

# takes 4 points and says if is_sqaure
def is_sqaure(points):
    distances = []

    for p1, p2 in combinations(points, 2):
        distances.append(find_distance(p1,p2))
    
    # we neeed to check all 6 as 4 edges is not enough
    # o just make sure 4 edged come first
    distances.sort()

    equal_sides = distances[0] > 0 and (distances[0] == distances[1] == distances[2] == distances[3] == distances[3])

    diagnels_equal = distances[4] == distances[5]

    return equal_sides and diagnels_equal


def count_squares_part_2(grid):
    coords = []

    for r, row in enumerate(grid):
        for c, point in enumerate(row):
            if point == '#':
                coords.append((r, c))

    count = 0 
    for four_pts in combinations(coords, 4):
        if is_sqaure(four_pts):
            count += 1

    return count


# ughhh its so slow it has to do so much dosnt it
# pre compute distances
#
def count_squares_part_2_attempts_2(grid):
    coords = [
        (r, c)
        for r, row in enumerate(grid)
        for c, point in enumerate(row)
        if point == '#'
    ]
    n = len(coords)

    # Precompute squared distances between every pair once
    dist = [
        [(r1 - r2) ** 2 + (c1 - c2) ** 2 for r2, c2 in coords]
        for r1, c1 in coords
    ]

    count = 0
    for a in range(n):
        da = dist[a]
        for b in range(a + 1, n):
            dab = da[b]
            db = dist[b]
            for c in range(b + 1, n):
                # Check if (a, b, c) can even be 3 corners of a square
                x, y, z = sorted((dab, da[c], db[c]))
                if x != y or z != 2 * x:
                    continue  # Skip ALL 'd' points for this trio

                dc = dist[c]
                for d in range(c + 1, n):
                    d1, d2, d3, d4, d5, d6 = sorted((dab, da[c], da[d], db[c], db[d], dc[d]))
                    if d1 == d2 == d3 == d4 and d5 == d6:
                        count += 1

    return count


grid = read_grid('/Users/leo.mclaughlin/code/advent-of-code/inputs/2026/day03.txt')

print(count_squares_part_2_attempts_2(grid))


