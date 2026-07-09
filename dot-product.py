# =====================================================================
# PART 1: dot_product as a PROCEDURE
# - v1, v2 : vectors represented as ARRAYS (Python lists)
# - ps     : passed BY REFERENCE. Since Python scalars are passed by
#            value, we simulate a true out-parameter using a mutable
#            1-element list -> ps[0] is what actually gets updated.
# =====================================================================
def dot_product(v1, v2, ps):
    """
    Procedure: computes dot product of v1 and v2, writes result into ps[0].
    Demonstrates PASS BY REFERENCE (ps is a mutable container).
    """
    k = len(v1)
    ps[0] = 0
    for i in range(k):          # nested loop level (inner, over components)
        ps[0] = ps[0] + v1[i] * v2[i]


# =====================================================================
# PART 2: Orthogonality check for n pairs, using the PROCEDURE.
# Outer loop over the n pairs = nested loop level (outer, over pairs)
# =====================================================================
def check_orthogonal_procedure(pairs):
    n = len(pairs)
    ps = [0]  # mutable container simulating an out-parameter (by reference)

    for i in range(n):                      # outer loop: over n pairs
        v1, v2 = pairs[i]
        dot_product(v1, v2, ps)             # call procedure -> ps updated by reference
        status = "ORTHOGONAL" if ps[0] == 0 else "NOT orthogonal"
        print(f"Pair {i+1}: v1={v1}, v2={v2} -> {status} (dot = {ps[0]})")


# =====================================================================
# PART 3: Same task, but dot_product is a FUNCTION.
# - v1, v2 still passed as arrays (by value / read-only use here)
# - result comes back via RETURN, not through a shared mutable ps
# =====================================================================
def dot_product_func(v1, v2):
    """
    Function: returns the dot product of v1 and v2 directly.
    Demonstrates PASS BY VALUE (inputs) + RETURN (output) instead of
    an out-parameter.
    """
    k = len(v1)
    ps = 0
    for i in range(k):                      # inner loop: over components
        ps = ps + v1[i] * v2[i]
    return ps


def check_orthogonal_function(pairs):
    n = len(pairs)

    for i in range(n):                      # outer loop: over n pairs
        v1, v2 = pairs[i]
        result = dot_product_func(v1, v2)   # call function -> value returned directly
        status = "ORTHOGONAL" if result == 0 else "NOT orthogonal"
        print(f"Pair {i+1}: v1={v1}, v2={v2} -> {status} (dot = {result})")


# =====================================================================
# DEMO
# =====================================================================
if __name__ == "__main__":
    pairs = [
        ([1, 0, 0], [0, 1, 0]),   # orthogonal  (dot = 0)
        ([1, 2, 3], [4, 5, 6]),   # not orthogonal (dot = 32)
        ([2, -1], [1, 2]),        # orthogonal  (dot = 0)
        ([1, 1], [1, 1]),         # not orthogonal (dot = 2)
    ]

    print("=== Using PROCEDURE (ps passed by reference) ===")
    check_orthogonal_procedure(pairs)

    print("\n=== Using FUNCTION (result returned) ===")
    check_orthogonal_function(pairs)
