#Detect cycle in an Undirect graph
class Stack:
    def __init__(self):
        self.s = []

    def push(self, x):
        self.s.append(x)

    def pop(self):
        if len(self.s) == 0:
            return -1
        return self.s.pop()

    def top(self):
        if len(self.s) == 0:
            return -1
        return self.s[-1]

    def size(self):
        return len(self.s)


n=6
edge=[(0, 1), (0, 3), (0, 4), (1, 2), (1, 5), (2, 4), (3, 4)]

#create a Adjuscent list
adjList = [[] for _ in range(n)]

for item in edge:
    x = item[0]
    y = item[1]

    adjList[x].append(y)
    adjList[y].append(x)


for i in range(n):
    print(i,"->",adjList[i])


ans = []
visited = [False]*n

def dfs(i, p, adjList, visited):
    visited[i] = True
    for x in adjList[i]:
        if x == p:
            continue
        if visited[x]:
            return True
        if dfs(x, i, adjList, visited):
            return True
    return False


has_cycle = False
for i in range(n):
    if not visited[i]:
        if dfs(i, -1, adjList, visited):
            has_cycle = True
            break

print("Cycle detected:", has_cycle)

            
