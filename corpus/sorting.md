# Sorting

## Simple quadratic sorts
Insertion sort grows a sorted prefix by sliding each new element left into place. It takes O(n^2) time in the worst case but only O(n) on input that is already nearly sorted, which is why it is used for small pieces inside faster algorithms. Selection sort repeatedly picks the smallest remaining element and always takes O(n^2).

## Merge sort
Merge sort splits the list in half, sorts each half recursively, and merges the two sorted halves in linear time. The recursion is log n levels deep, so the total is O(n log n) in every case. It needs extra memory for merging and it is stable, meaning equal keys keep their original order.

## Quick sort
Quick sort chooses a pivot, partitions the elements into those smaller and larger than the pivot, and recursively sorts the parts. On average it runs in O(n log n) and is fast in practice because it sorts in place. A consistently bad pivot, such as always the first element on already sorted input, causes O(n^2) behaviour; choosing the pivot at random makes this very unlikely.

## Lower bound and Python's sort
Any sort that only compares pairs of elements needs Omega(n log n) comparisons in the worst case. Counting sort and radix sort beat this bound by using the structure of integer keys instead of comparisons. Python's built-in sort is Timsort, a stable hybrid of merge sort and insertion sort that is very fast on partially ordered data.
