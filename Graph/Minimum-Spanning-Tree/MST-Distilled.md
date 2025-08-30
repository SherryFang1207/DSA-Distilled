### Note:

As with all other articles with the `*-distilled` suffix, this article is a distilled version of the selected topic.

Distilled versions are intended for readers who already have a foundational grasp of the terms and logical reasoning involved. They are designed to be read through quickly, typically within about an hour.

If you find any terms or reasoning here too abstract or unclear, I recommend first reading the `*-comprehensive` version.

---

# Contents

1. What is MST
2. Why we need MST
3. How to contruct MST
4. Classic Problem

---

## What is MSP

MSP is the minimum spanning tree of a graph in which:

1. connects n nodes using (n - 1) edges
2. with lowest edge weight sum possible (i.e. cheapest MST)

---

## Why we need MST

As UnionFind data structure gives us the knowledge of each component in graph, MST gives us the tree to have each component (disjoint set) connected internally with minimum cost. This can avoid unnecessary union (merge) action for unionfind, and wipe out unnecessary links from a network while maintaining its connectivity.

---

## How to construct MST

Common algorithms for MST tested in interviews are Prim’s and Kruskal’s algorithms. They both follow the cut property:

For any cut `C` of the graph, if the weight of an edge `E` in the cut-set of `C` is strictly smaller than the weights of all other edges of the cut-set of `C`, then this edge belongs to all MSTs of the graph.

### Prim

Prim algo. finds MST for one component of a potentially disconnected graph. It only considers two sets: ‘known set’ and ‘unknown set’, and crossing edges between them. Prim think in nodes: once all nodes are added to known set, algo. ends.

1. Initialize a tree with a single vertex, chosen arbitrarily from the graph.
2. Grow the tree by one edge: Of the edges that connect the tree to vertices not yet in the tree, find the minimum-weight edge, and transfer it to the tree.
3. Repeat step 2 (until all vertices are in the tree).

### Kruskal

Kruskal algo. finds MST for all components of a potentially disconnected graph (together they form a MSF). It considers all disjoint sets, and crossing edges between them. Kruskal thinks in edges: once (n-1) edges have been added to one component (i.e. unioned (n-1) node pairs) , a connected component with n nodes is formed.

1. Sort all edges by weight in ascending order.
2. Initialize a UnionFind data structure to keep track of all components in graph.
3. Select the edge with lowest weight. If adding this edge to MST won’t lead to cycle (i.e. the ends of edge are of different components), add the edge to MST (i.e. perform union operation on two nodes).
4. Repeat step 2 (until all vertices are in the tree).

---

## Classic Problem & Implementation

Below are solutions of classic MST problem: https://leetcode.com/problems/min-cost-to-connect-all-points/description/.

### Kruskal Algo

Note we use min heap here and never push in new elems since first constructed (i.e. no re-ordering which cost O(logn)). Heapify only takes O(n).

```python
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        if not points or len(points) == 0:
            return 0
        size = len(points)
        pq = []
        uf = UnionFind(size)

        for i in range(size):
            x1, y1 = points[i]
            for j in range(i + 1, size):
                x2, y2 = points[j]
                # Calculate the distance between two coordinates.
                cost = abs(x1 - x2) + abs(y1 - y2)
                edge = Edge(i, j, cost)
                pq.append(edge)

        # Convert pq into a heap.
        heapq.heapify(pq)

        result = 0
        count = size - 1
        while pq and count > 0:
            edge = heapq.heappop(pq)
            if not uf.connected(edge.point1, edge.point2):
                uf.union(edge.point1, edge.point2)
                result += edge.cost
                count -= 1
        return result

class Edge:
    def __init__(self, point1, point2, cost):
        self.point1 = point1
        self.point2 = point2
        self.cost = cost

    def __lt__(self, other):
        return self.cost < other.cost

class UnionFind:
    def __init__(self, size):
        self.root = [i for i in range(size)]
        self.rank = [1] * size

    def find(self, x):
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            if self.rank[rootX] > self.rank[rootY]:
                self.root[rootY] = rootX
            elif self.rank[rootX] < self.rank[rootY]:
                self.root[rootX] = rootY
            else:
                self.root[rootY] = rootX
                self.rank[rootX] += 1

    def connected(self, x, y):
        return self.find(x) == self.find(y)

if __name__ == "__main__":
    points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
    solution = Solution()
    print(f"points = {points}")
    print(f"Minimum Cost to Connect Points = {solution.minCostConnectPoints(points)}")
```

### Prim’s Algo

Prim’s algo spares the use of Unionfind (disjoint set) DS as Prim’s algo expands one node at a time by only looking at the neighbors available one edge away from current ‘known’ component on build.

```python
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        if not points or len(points) == 0:
            return 0
        size = len(points)
        pq = []
        visited = [False] * size
        result = 0
        count = size - 1
        # Add all edges from points[0] vertexs
        x1, y1 = points[0]
        for j in range(1, size):
            # Calculate the distance between two coordinates.
            x2, y2 = points[j]
            cost = abs(x1 - x2) + abs(y1 - y2)
            edge = Edge(0, j, cost)
            pq.append(edge)

        # Convert pq to a heap.
        heapq.heapify(pq)

        visited[0] = True
        while pq and count > 0:
            edge = heapq.heappop(pq)
            point1 = edge.point1
            point2 = edge.point2
            cost = edge.cost
            if not visited[point2]:
                result += cost
                visited[point2] = True
                for j in range(size):
                    if not visited[j]:
                        distance = abs(points[point2][0] - points[j][0]) + \
                                   abs(points[point2][1] - points[j][1])
                        heapq.heappush(pq, Edge(point2, j, distance))
                count -= 1
        return result

class Edge:
    def __init__(self, point1, point2, cost):
        self.point1 = point1
        self.point2 = point2
        self.cost = cost

    def __lt__(self, other):
        return self.cost < other.cost

if __name__ == "__main__":
    points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
    solution = Solution()
    print(f"points = {points}")
    print(f"Minimum Cost to Connect Points = {solution.minCostConnectPoints(points)}")
```
