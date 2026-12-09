from collections import deque
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.helpers import read_rows


def parse_instructions(rows) -> dict[str, tuple]:
    locations = {}

    for row in rows:
        parts = row.strip().split()
        if not parts:
            continue

        name = parts[0]

        if parts[2] == "at":
            x, y = map(int, parts[3].split(","))
            locations[name] = ("at", x, y)
        elif parts[2] == "between":
            locations[name] = ("between", parts[3], parts[5])
        elif parts[3] == "from":
            dx, dy = map(int, parts[2].split(","))
            locations[name] = ("from", dx, dy, parts[4])
        else:
            raise ValueError(f"Unrecognized instruction: {row}")

    return locations


def find_shovel(instructions: dict[str, tuple]) -> tuple[int, int]:
    known = {}
    stack = ["X"]

    while stack:
        location = stack[-1]

        if location in known:
            stack.pop()
            continue

        instruct = instructions[location]

        if instruct[0] == "at":
            known[location] = (instruct[1], instruct[2])
            stack.pop()

        elif instruct[0] == "from":
            dx, dy, ref = instruct[1], instruct[2], instruct[3]
            if ref in known:
                rx, ry = known[ref]
                known[location] = (rx + dx, ry + dy)
                stack.pop()
            else:
                stack.append(ref)

        elif instruct[0] == "between":
            a, b = instruct[1], instruct[2]
            if a in known and b in known:
                ax, ay = known[a]
                bx, by = known[b]
                known[location] = ((ax + bx) // 2, (ay + by) // 2)
                stack.pop()
            else:
                if a not in known:
                    stack.append(a)
                if b not in known:
                    stack.append(b)

    print(known)
    return known["SHOVEL"]


grid = read_rows("2026/day07.txt")
instructions = parse_instructions(grid)
print(instructions)
print(find_shovel(instructions))
