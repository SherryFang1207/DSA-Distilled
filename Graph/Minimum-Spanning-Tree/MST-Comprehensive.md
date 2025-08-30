# Contents

1. Spanning Tree
2. Minimum Spanning Tree
3. Applications (Why care)
4. Algorithms (they are both greedy - in different ways)
   1. Prim’s Algo.
   2. Kruskal’s Algo.
5. Classic Interview Questions
6. Citations

---

## Spanning Tree & MST Definitions

Wiki Definition: https://en.wikipedia.org/wiki/Spanning_tree

A **tree** is an graph in which every pair of distinct vertices is connected by *exactly one* path, or equivalently, a connected acyclic graph. Since tree is acylic, there is exactly (n - 1) edges connecting a tree of n nodes.

**Spanning tree** *T* of an undirected graph *G* is a subgraph that is a [tree](<https://en.wikipedia.org/wiki/Tree_(graph_theory)>) which includes all of the vertices of *G*.In general, a graph may have several spanning trees, but a graph that is not connected will not contain a spanning tree. A graph having more than one component could have one spanning tree connecting each component, and thus these spanning trees together form the spanning forest for this un-connected graph.

**Minimum spanning tree MST** of a weighted graph is a spanning tree (subgraph) which has the minimum edge weight sum possible.

---

## Applications

1. In path-finding graph algorithms, building (expanding existing) MST is one internal step, as a mean to explore the graph from random or specified entry point.
2. Spanning tree is widely used in network topology and protocols like [Spanning Tree Protocol](https://en.wikipedia.org/wiki/Spanning_Tree_Protocol), which by creating a spanning tree of a graph, all nodes are connected via the one and only path included in spanning tree. All links not included in spanning tree can be deleted without affecting the connectivity of the graph.
   1. How to build roads to connect all homes with the lowest possible cost?

<aside>
💡

Think of spanning trees are different ways for us to union a group of nodes. The minimum spanning tree is the one with the lowest edge weight sum.

</aside>

---

## Algorithms

A cut of the graph is a way of partitioning the graph into multiple components. Edges that connects different components are crossing edges.

Algorithms to build MST are based on the cut property:

For any cut `C` of the graph, if the weight of an edge `E` in the cut-set of `C` is strictly smaller than the weights of all other edges of the cut-set of `C`, then this edge belongs to all MSTs of the graph.

### Kruskal’s algorithm

Kruskal’s algo. is a [greedy algorithm](https://en.wikipedia.org/wiki/Greedy_algorithm) that in each step adds to the forest the lowest-weight edge that will not form a [cycle](<https://en.wikipedia.org/wiki/Cycle_(graph_theory)>). The key steps of the algorithm are [sorting](https://en.wikipedia.org/wiki/Sorting) and the use of a [disjoint-set data structure](https://en.wikipedia.org/wiki/Disjoint-set_data_structure) to detect cycles. Its running time is dominated by the time to sort all of the graph edges by their weight.

A minimum spanning tree of a connected weighted graph is a connected subgraph, without cycles, for which the sum of the weights of all the edges in the subgraph is minimal. For a disconnected graph, a minimum spanning forest is composed of a minimum spanning tree for each [connected component](<https://en.wikipedia.org/wiki/Connected_component_(graph_theory)>).

**Greedy Proof:**

1. The minimum spanning tree connecting all nodes in graph must be composed of minimum spanning forest.
2. Each MST in MSF is constructed by connecting all minimum costly edges that don’t cause cycle.

**Algorithm Steps:**

1. Find all edges in the graph. Sort all edges by their weights.
2. To construct a MST (suppose graph is connected and has n nodes), we need exactly (n - 1) edges.
3. Start with no edges in MST.
4. While MST is not fully constructed (i.e. edges in MST are less than (n - 1)):
   1. Select the least costly edge from sorted edge list
   2. If adding this min-cost edge will form a cycle (i.e. src and dest nodes of the edge are already in one component, checked by unionfind data structure), we skip this edge because:
      1. MST is a tree, which does not allow cycle
      2. Even if cycle is allowed, for minimum total weight, we don’t need more than one path between two nodes since extra paths add extra edge weight.
   3. If adding this min-cost edge will not form a cycle (i.e. src and dest are in different components), we add this edge to MST.
      1. Update total MST weight sum
      2. Record this edge by union the two nodes in UnionFind DS.
5. Once contructed, return.

**Time Complexity:**

Its running time is dominated by the time to sort all of the graph edges by their weight. Sorting will take *O*(*E*log*E*) time.

**Space Complexity:**

O(V), where V represents the number of vertices. Keeping track of the root of every vertex in the union-find data structure requires O(V) space. However, depending on the sorting algorithm used, different amounts of auxiliary space will be required to sort the list of edges in place. For instance, Timsort (used by default in python) requires O(E) space in the worst-case scenario.

---

### Prim’s Algorithm

Wiki Definition: https://en.wikipedia.org/wiki/Prim%27s_algorithm

Prim’s algorithm is used to find MST in one component of a disconnected graph, or MST for a connected graph (a graph with only one component).

Kruskal’s algo. finds the minimum spanning forest in a possibly disconnected graph because it prioritizes minminum edge weight among all edges in graph. Prim’s algo, in contrast, greedily build upon one entry node and expand the component one node at a time (thus disconnected components can never be reached & processed).

However, running Prim's algorithm separately for each [connected component](<https://en.wikipedia.org/wiki/Connected_component_(graph_theory)>) of the graph, it can also be used to find the minimum spanning forest.

Algo. Steps:

1. Initialize a tree with a single vertex, chosen arbitrarily from the graph.
2. Grow the tree by one edge: Of the edges that connect the tree to vertices not yet in the tree, find the minimum-weight edge, and transfer it to the tree.
3. Repeat step 2 (until all vertices are in the tree).

Time Complexity:

The time complexity of Prim's algorithm depends on the data structures used for the graph and for ordering the edges by weight, which can be done using a [priority queue](https://en.wikipedia.org/wiki/Priority_queue).

Space Complexity:

We need O(V) space to store V vertices in seen set to avoid duplicates in one component; O(E) space if we need to store all edges.

---

## Comparison: Kruskal vs. Prim

Both algorithms utilizes cut property:

For two disconnected components in a graph, the lightest crossing edge must be part of the MST connecting these two components.

### Prim

Start with one node and build a ‘known component’. All rest of the nodes together form the ‘unknown component’.

Following the cut property, the lightest edge reaching outward from known set to unknown set must be part of MST.

Repeat the process until all nodes in unknown set have been merged into known set, one node at a time.

### Kruskal

Each node is a component by itself. For every edge ranked by edge weight in ascending order, it must be the lightest crossing edge of two disconnected components if both ends of the edge do not belong to one component (i.e. have different root).

Repeat this process will leads to MSF for disconnected graph or MST for a connected graph.

---

## Implementation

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
