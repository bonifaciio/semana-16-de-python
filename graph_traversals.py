import heapq

# ============================================
# DFS (Ejercicio 1)
# ============================================
def dfs(graph, start):
    visited = set()
    stack = [start]
    result = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in reversed(graph.neighbors(node)):
                if neighbor not in visited:
                    stack.append(neighbor)

    return result

# ============================================
# BFS (Ejercicio 1)
# ============================================
def bfs(graph, start):
    visited = set()
    queue = [start]
    result = []
    visited.add(start)

    while queue:
        node = queue.pop(0)
        result.append(node)

        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result

# ============================================
# Shortest Path Unweighted → BFS por niveles
# (Ejercicio 2)
# ============================================
def shortest_path_unweighted(graph, start):

    from collections import deque

    distances = {start: 0}
    paths = {start: [start]}

    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph.neighbors(node):
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                paths[neighbor] = paths[node] + [neighbor]
                queue.append(neighbor)

    result = {}
    for city in distances:
        result[city] = (distances[city], paths[city])

    return result

# ============================================
# DIJKSTRA – Caminos más cortos con pesos
# (Ejercicio 3)
# ============================================
def dijkstra_shortest_path(graph, start):
    distances = {start: 0}
    paths = {start: [start]}

    pq = [(0, start)]  # (distancia acumulada, nodo)

    while pq:
        current_dist, node = heapq.heappop(pq)

        if current_dist > distances.get(node, float("inf")):
            continue

        # 🔥 vecinos deben venir con peso (v, w)
        for neighbor, weight in graph.neighbors_with_weights(node):
            new_dist = current_dist + weight

            if new_dist < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_dist
                paths[neighbor] = paths[node] + [neighbor]
                heapq.heappush(pq, (new_dist, neighbor))

    result = {}
    for city in distances:
        result[city] = (distances[city], paths[city])

    return result
