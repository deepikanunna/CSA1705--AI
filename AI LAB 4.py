import heapq
graph1 = {
    'S': [('A', 1), ('G', 12)],
    'A': [('B', 3), ('C', 1)],
    'B': [('D', 2)],
    'C': [('D', 1), ('G', 2)],
    'D': [('G', 3)],
    'G': []
}

graph2 = {
    'V1': [('V2', 9), ('V3', 4)],
    'V2': [('V1', 9), ('V3', 2), ('V4', 7), ('V5', 8)],
    'V3': [('V1', 4), ('V2', 2), ('V4', 1), ('V5', 6)],
    'V4': [('V2', 7), ('V3', 1), ('V5', 4), ('V6', 8)],
    'V5': [('V2', 8), ('V3', 6), ('V4', 4), ('V6', 2)],
    'V6': [('V4', 8), ('V5', 2)]
}

def ucs(graph, start, goal):
    # priority queue: always expand the cheapest path first
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)

        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path, cost

        for neighbour, weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(pq, (cost + weight, neighbour, path + [neighbour]))

    return None, float('inf')

path, cost = ucs(graph1, 'S', 'G')
print(" -> ".join(path), "| Cost:", cost)

path, cost = ucs(graph2, 'V1', 'V6')
print(" -> ".join(path), "| Cost:", cost)
