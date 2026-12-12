# Trees and binary search trees

## Tree vocabulary
A tree is a hierarchy of nodes with a single root. Nodes without children are leaves. The depth of a node is the number of edges from the root to it, and the height of a tree is the largest depth of any node. A binary tree allows at most two children per node, called left and right.

## Traversals
A preorder traversal visits a node before its children, a postorder traversal visits the children first, and an inorder traversal of a binary tree visits the left subtree, then the node, then the right subtree. Level-order traversal visits nodes by depth using a queue. Each traversal touches every node once, so it takes linear time.

## Binary search trees
In a binary search tree every key in a node's left subtree is smaller than the node's key, and every key in the right subtree is larger. Searching starts at the root and goes left or right at each step, so it takes time proportional to the height. An inorder traversal of a binary search tree lists the keys in sorted order. Deleting a node with two children replaces it with its inorder successor or predecessor.

## Balance
If keys arrive in sorted order, a plain binary search tree degenerates into a path and operations become linear. Balanced trees such as AVL trees, red-black trees and 2-4 trees restructure themselves with rotations or node splits to keep the height logarithmic, so search, insert and delete all stay O(log n).
