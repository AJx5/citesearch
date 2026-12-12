# Linked lists

## Singly linked lists
A singly linked list is a chain of nodes where each node stores a value and a reference to the next node. The list keeps a reference to the head, and often to the tail. Inserting at the head is constant time because only a couple of references change. Finding the k-th element is linear time, since there is no index arithmetic: you must walk from the head.

## Doubly linked lists
In a doubly linked list each node also points to the previous node. This makes deleting a node in constant time possible when you already hold a reference to it, and it allows walking backwards. Sentinel nodes, a dummy header and trailer, remove special cases for empty lists and for operations at the ends.

## Arrays versus linked lists
Dynamic arrays give constant-time access by index and are friendly to the CPU cache, because elements sit next to each other in memory. Linked lists avoid the occasional expensive resize of an array, but every node carries extra memory for its references and nodes may be scattered across memory. For most everyday tasks an array-based list is faster in practice.

## Positional lists
A positional list hands out position objects that wrap nodes, so a user can insert before or after a known position without searching. Validation checks that a position belongs to the list and has not been deleted.
