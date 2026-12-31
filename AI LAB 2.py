from collections import deque
graph={'1':['2','3'],
'3':[],
'2':['1','4','5'],
'4':['2','5'],
'5':['4','2']}
def bfs(graph,start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(graph[node])

    return visited

path = bfs(graph, '1')
print(" -> ".join(path))

from collections import deque
graph={'1':['2','3'],
'3':[],
'2':['1','4','5'],
'4':['2','5'],
'5':['4','2']}
def dfs(graph, node, visited=None):
    if visited is None:
        visited = []

    visited.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

    return visited
path = dfs(graph, '1')
print(" -> ".join(path))
