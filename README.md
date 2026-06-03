# Data Structures(Python)
Python implementations of core data structures and algorithms. Covers hash tables, binary search trees, finite automaton graphs, and sorting and search algorithm benchmarks with empirical timing analysis.
# Structure
```text
Data-Structures-Python-/
├──Hash-Table/
│   └──question1.py
├──BST/
│   └──question2.py
├──Automaton/
│   └──HW5.py
└──Sorting/
├──bubble_sort.py
├──insertion_sort.py
├──selection_sort.py
├──question5.py
├──sort-test.py
└──search-test.py
```
# Hash Table with Ordered List Chaining
File:`Hash-Table/question1.py`

A hash table that resolves collisions by chaining with an ordered linked list at each slot. Supports key insertion, key replacement on duplicate, and ordered search within each chain.

Classes:`Node`,`OrderedList`,`HashTable`

Key operations:
- `put(key,data)`—inserts or updates; maintains sorted order within the chain
- `get(key)`—returns the node for a given key
- `slot_size(key)`—returns the number of entries in a slot
- `slot_content(key)`—returns the full ordered list at a slot

Concepts:hash functions, collision handling, linked list insertion sort, separate chaining
# Binary Search Tree
File:`BST/question2.py`

A full BST implementation supporting insertion, search, deletion, and tree traversal. Deletion handles all three cases:leaf node, one child, and two children via in-order successor splicing.

Classes:`TreeNode`,`BinarySearchTree`

Key operations:
- `put(key,val)`—recursive insertion
- `get(key)`—recursive search
- `delete(key)`—full deletion with successor finding
- `findSuccessor()`/`findMin()`—in-order successor traversal

Concepts:BST invariant, recursive insertion and search, in-order successor, node splicing
# Finite Automaton Graph
File:`Automaton/HW5.py`

`Edge` and `Vertex` classes for modeling a finite automaton as a directed graph. Each vertex holds an edge list and an accepting state flag. `followEdge(symbol)` traverses the graph by matching input symbols to edge labels.

Classes:`Edge`,`Vertex`

Concepts:directed graphs, NFA/DFA modeling, adjacency list representation, state machines
# Sorting and Search Benchmarks
Files:`Sorting/`

Three sorting algorithms implemented from scratch and benchmarked against each other, plus linear and binary search benchmarked across list sizes up to 10 million elements.

Sorting
|File|Algorithm|Time Complexity|
|---|---|---|
|`bubble_sort.py`|Bubble sort|O(n²)|
|`insertion_sort.py`|Insertion sort|O(n²)|
|`selection_sort.py`|Selection sort|O(n²)|
|`question5.py`|3-way merge sort|O(n log n)|

`sort-test.py` runs all three O(n²) sorts on the same randomly generated list at sizes 1,000/10,000/15,000 and prints wall-clock times. Results confirm selection sort is fastest at small sizes, bubble sort slowest at all sizes.

`search-test.py` benchmarks linear search vs binary search (with sort time included) across list sizes of 100,000/1,000,000/10,000,000, averaged over 10 runs each.

Key finding:binary search without sort cost is ~10–50× faster than linear search; when sort time is included, linear search is faster for one-time lookups on unsorted data.
# Concepts Covered
|Concept|File|
|---|---|
|Hash functions and collision resolution|`question1.py`|
|Ordered linked list insertion|`question1.py`|
|BST insertion, search, deletion|`question2.py`|
|In-order successor and node splicing|`question2.py`|
|Directed graph/automaton modeling|`HW5.py`|
|Divide and conquer(3-way merge sort)|`question5.py`|
|Empirical algorithm benchmarking|`sort-test.py`,`search-test.py`|
|Binary search vs linear search tradeoffs|`search-test.py`|
