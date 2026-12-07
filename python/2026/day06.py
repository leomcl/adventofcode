from collections import defaultdict, deque
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.helpers import read_rows


type Graph = dict[int, set[int]]


def parse_rows(rows):
    parsed = []
    for row in rows:
        left, right = row.split("-", maxsplit=1)
        first_val = int(left.strip())
        rest_vals = [int(v.strip()) for v in right.split(",") if v.strip()]
        parsed.append((first_val, rest_vals))
    return parsed


def build_grpah(rows) -> Graph:
    graph: Graph = defaultdict(set)

    for node, children in rows:
        for child in children:
            graph[node].add(child)
            graph[child].add(node)

    return graph


def bfs(graph, start_nodes):
    queue = deque(start_nodes)
    visted = set(start_nodes)

    while queue:
        curr = queue.popleft()

        for kid in graph[curr]:
            if kid not in visted:
                queue.append(kid)
                visted.add(kid)

    return curr


grid = read_rows("2026/day06.txt")


graph = build_grpah(parse_rows(grid))
corners = [node for node, children in graph.items() if len(children) == 2]

print(bfs(graph, corners))

# so first build the graph
#
# we have array of nodes
#
# each node will be
# val, connected points [],
#
# how do i make that stuct in pyhton?
#
#
#
#
# we allso need to parse the values.
# so we can use  the grid to make it a arrya of strings, then parse each item
