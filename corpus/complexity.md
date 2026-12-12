# Algorithm analysis

## Why count operations
Measuring wall-clock time depends on the machine, the language and the input, so algorithms are compared by how their number of primitive operations grows with the input size n. Constant factors and lower-order terms are dropped because the growth rate dominates for large inputs.

## Big-O, Big-Omega and Big-Theta
f(n) is O(g(n)) if, beyond some n0, f(n) is at most a constant times g(n): an upper bound. Big-Omega is the matching lower bound, and Big-Theta means both hold, so the growth rate is pinned exactly. Common classes, from fastest to slowest growth, are constant, logarithmic, linear, n log n, quadratic, cubic and exponential.

## Amortized analysis
Some operations are usually cheap but occasionally expensive. Appending to a dynamic array costs constant time until the array is full, when everything is copied into an array twice as large. Spread over many appends, the total copying is linear, so each append costs constant amortized time. Growing by a fixed amount instead of doubling would make appends linear on average.

## Recursion and recurrences
The running time of a recursive algorithm is described by a recurrence. Binary search satisfies T(n) = T(n/2) + O(1), which solves to O(log n). Merge sort satisfies T(n) = 2T(n/2) + O(n), which solves to O(n log n). A naive recursive Fibonacci makes two calls per level and grows exponentially, while memoization brings it down to linear time.
