from collections import deque
graph={'0':['1'],
'1':['0','2','3'],
'2':['1','3'],
'3':['1','2','4'],
'4':['3','6','5'],
'5':['4','7'],
'7':['6','5'],
'6':['4','7']}
def bfs(graph,start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(graph[node])

    return visited

path = bfs(graph, '0')
print(" -> ".join(path))
def dfs(graph, node, visited=None):
    if visited is None:
        visited = []

    visited.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

    return visited
path = dfs(graph, '0')
print(" -> ".join(path))
