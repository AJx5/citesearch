# Heaps and priority queues

## Priority queues
A priority queue returns the item with the smallest key first, regardless of insertion order. Hospitals triaging patients, event simulations and Dijkstra's shortest path algorithm all need one. An unsorted list gives fast insertion but slow removal of the minimum; a sorted list gives the opposite trade-off.

## Binary heaps
A binary heap is a complete binary tree where every parent's key is less than or equal to its children's keys. Because the tree is complete, it is stored compactly in an array: the children of index i live at 2i+1 and 2i+2, and the parent of index j lives at (j-1)//2. The minimum is always at index 0.

## Heap operations
To insert, append the item at the end and bubble it up, swapping with its parent while it is smaller. To remove the minimum, move the last item to the root and bubble it down, swapping with its smaller child. Both operations follow one root-to-leaf path, so they run in O(log n). Building a heap from n items with bottom-up construction takes only O(n), which is faster than n separate insertions.

## Heap sort and Python
Heap sort builds a heap and removes the minimum n times, sorting in O(n log n) without extra memory. Python's heapq module implements a min-heap on an ordinary list; to simulate a max-heap, push negated keys.
