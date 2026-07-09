# Algorithm Solutions

Solutions to two algorithm problems, implemented in Python.

## Problem 1 — Sum of Distinct Elements (`problem1_distinct_sum.py`)

Given two sets (arrays), find the sum of elements that appear in only
one of the two sets (i.e. not common to both).

**Approach (array-based, no hashing):**
1. Initialize `sum = 0`.
2. For each element in Set1, linearly search Set2. If not found, add it to `sum`.
3. Do the same in reverse: for each element in Set2, linearly search Set1. If not found, add it to `sum`.

**Example**
```
Set 1 : [3, 1, 7, 9]
Set 2 : [2, 4, 1, 9, 3]
Output: 13   (distinct elements: 7, 2, 4)
```

**Run it**
```bash
python3 problem1_distinct_sum.py
```

**Complexity:** O(n·m) time, O(1) extra space.

---

## Problem 2 — Dot Product & Orthogonality (`problem2_dot_product.py`)

1. `dot_product` implemented as a **procedure**: vectors are arrays, and the
   result `ps` is passed **by reference** (a mutable container) rather than returned.
2. An algorithm checks, for `n` pairs of vectors, whether each pair is
   orthogonal (dot product == 0), calling the procedure above.
3. The same algorithm is re-implemented using a **function** version of
   `dot_product` that **returns** the result directly instead of using
   an out-parameter.

**Run it**
```bash
python3 problem2_dot_product.py
```

**Sample output**
```
=== Using PROCEDURE (ps passed by reference) ===
Pair 1: v1=[1, 0, 0], v2=[0, 1, 0] -> ORTHOGONAL (dot = 0)
Pair 2: v1=[1, 2, 3], v2=[4, 5, 6] -> NOT orthogonal (dot = 32)
...

=== Using FUNCTION (result returned) ===
Pair 1: v1=[1, 0, 0], v2=[0, 1, 0] -> ORTHOGONAL (dot = 0)
...
```

## Requirements
- Python 3.x (no external libraries needed)
