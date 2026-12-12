# Hash tables

## How hashing works
A hash table stores key-value pairs in an array of buckets. A hash function turns a key into an integer, and a compression step, usually taking the remainder modulo the table size, maps it to a bucket index. Good hash functions spread keys evenly so that buckets stay short. In Python, dictionaries and sets are hash tables.

## Collisions
Two different keys can land in the same bucket; this is a collision. Separate chaining stores a small list in each bucket. Open addressing instead probes other slots in the array: linear probing tries the next slot, quadratic probing jumps by growing steps, and double hashing uses a second hash function to choose the step size. Deleting under open addressing needs a special marker so that later searches do not stop early.

## Load factor and resizing
The load factor is the number of stored items divided by the number of buckets. As it rises, collisions become more frequent and operations slow down. Tables therefore grow, typically doubling, once the load factor passes a threshold such as 0.5 to 0.75, and every item is rehashed into the larger array. Because resizes are rare, insertion is still constant time on average, an amortized bound.

## Expected versus worst case
Lookups, insertions and deletions take expected constant time with a good hash function. In the worst case, when every key collides, they degrade to linear time. Keys must be immutable, which is why a Python list cannot be a dictionary key but a tuple can.
