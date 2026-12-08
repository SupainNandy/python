import heapq

def shortestReach(n, edges, s):
    adjList = [[] for _ in range(n)]
    for x, y, w in edges:
        adjList[x].append([y, w])
        adjList[y].append([x, w])

    visited = [False] * n
    dist = [float('inf')] * n
    dist[s] = 0

    heap = []
    heapq.heappush(heap, (0, s))

    while len(heap) > 0:
        d, u = heapq.heappop(heap)

        if visited[u]:
            continue
        visited[u] = True

        for v, w in adjList[u]:
            if not visited[v] and d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))

    return dist
