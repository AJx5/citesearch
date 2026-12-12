# Stacks and queues

## Stack basics
A stack keeps items in last-in, first-out order. The two core operations are push, which places an item on top, and pop, which removes the most recently pushed item. Both run in constant time when the stack is backed by a dynamic array, because all the work happens at the end of the array. Peeking at the top without removing it is also constant time.

## Where stacks show up
Function calls are tracked on a call stack, which is why very deep recursion can overflow. Undo buttons, matching brackets in an expression, and depth-first search all rely on a stack. To check whether parentheses are balanced, push every opening bracket and pop when a closing bracket arrives; the expression is balanced if every pop matches and the stack ends empty.

## Queue basics
A queue keeps items in first-in, first-out order: enqueue adds at the back and dequeue removes from the front. Removing from the front of a Python list is slow because every remaining element shifts left, so a circular array or collections.deque is used instead. A circular array keeps a front index and wraps around with modulo arithmetic, giving constant-time enqueue and dequeue.

## Where queues show up
Breadth-first search visits nodes level by level using a queue. Printers, task schedulers and network buffers process requests in arrival order. A double-ended queue, or deque, allows adding and removing at both ends in constant time.
