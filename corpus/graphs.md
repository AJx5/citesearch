# Graphs

## Representations
A graph is a set of vertices joined by edges, which may be directed or undirected and may carry weights. An adjacency matrix uses a V-by-V table and answers whether an edge exists in constant time, but always needs memory proportional to V squared. An adjacency list stores, for each vertex, the list of its neighbours, using memory proportional to V plus E, which suits sparse graphs.

## Depth-first and breadth-first search
Depth-first search follows one path as far as it can before backtracking, using recursion or an explicit stack. Breadth-first search explores all neighbours at the current distance before moving further, using a queue, and so finds shortest paths in unweighted graphs. Both run in O(V + E) with an adjacency list.

## Shortest paths with weights
Dijkstra's algorithm finds shortest paths from one source when all edge weights are non-negative. It repeatedly takes the unvisited vertex with the smallest known distance from a priority queue and relaxes its outgoing edges. With a binary heap it runs in O((V + E) log V). Negative edge weights break its greedy assumption.

## Topological order and spanning trees
A topological sort orders the vertices of a directed acyclic graph so that every edge points forward, which is useful for scheduling tasks with prerequisites. A minimum spanning tree connects all vertices of a weighted undirected graph with the least total weight; Prim's and Kruskal's algorithms both build one greedily.
