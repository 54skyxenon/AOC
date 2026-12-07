from typing import List, Dict, Set
from collections import Counter, defaultdict, deque


def make_graph(lines: List[str]) -> Dict[int, Set[int]]:
    graph = defaultdict(set)

    for line in lines:
        node, neighbors = line.split('-')
        node = int(node)
        neighbors = list(map(int, neighbors.split(',')))
        for neighbor in neighbors:
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    return graph


def part_1(lines: List[str]) -> int:
    graph = make_graph(lines)
    corners = [node for node in graph if len(graph[node]) == 2]

    by_dist = defaultdict(Counter)
    for corner in corners:
        dist = dict({corner: 0})
        bfs = deque([corner])
        while bfs:
            node = bfs.popleft()
            for neighbor in graph[node]:
                if neighbor not in dist:
                    dist[neighbor] = dist[node] + 1
                    bfs.append(neighbor)
        for node, dist_from_corner in dist.items():
            by_dist[dist_from_corner][node] += 1

    for _d, nodes_counter in by_dist.items():
        for node, count in nodes_counter.items():
            if count == 4:
                return node

    raise ValueError('No solution for part 1')


def part_2(lines: List[str]) -> str:
    graph = make_graph(lines)

    # Compute all-pairs shortest path distance
    apsp = defaultdict(dict)
    for start_node in graph:
        apsp[start_node][start_node] = 0
        bfs = deque([start_node])
        while bfs:
            node = bfs.popleft()
            for neighbor in graph[node]:
                if neighbor not in apsp[start_node]:
                    apsp[start_node][neighbor] = apsp[start_node][node] + 1
                    bfs.append(neighbor)

    confirmed = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    while len(confirmed) < len(graph):
        newly_confirmed = dict()

        for node in confirmed:
            possible = [(confirmed[node][0] + dx, confirmed[node][1] + dy) for dx, dy in [(0, -1), (0, 1), (1, 0), (-1, 0)]]
            for neighbor in graph[node] - confirmed.keys():
                possible_assignments = []
                for coordinate in possible:
                    if all(apsp[other_node][neighbor] == abs(coordinate[0] - confirmed[other_node][0]) + abs(coordinate[1] - confirmed[other_node][1]) for other_node in confirmed):
                        possible_assignments.append(coordinate)

                # Lock-in a new answer if there's only one not ruled out
                if len(possible_assignments) == 1:
                    newly_confirmed[neighbor] = possible_assignments[0]

        confirmed.update(newly_confirmed)

    return f'{confirmed[2026][0]},{confirmed[2026][1]}'


with open('input/day06.txt') as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    print(part_1(lines))
    print(part_2(lines))
