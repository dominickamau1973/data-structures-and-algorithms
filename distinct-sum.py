def sum_distinct(set1, set2):
    
    n = len(set1)
    m = len(set2)
    total = 0  # sum = 0

    # ---- Pass 1: elements of set1 not present in set2 ----
    for i in range(n):                 # outer loop over set1
        found = False
        for j in range(m):             # inner loop over set2
            if set1[i] == set2[j]:
                found = True
                break
        if not found:
            total += set1[i]

    # ---- Pass 2 (vice versa): elements of set2 not present in set1 ----
    for j in range(m):                 # outer loop over set2
        found = False
        for i in range(n):             # inner loop over set1
            if set2[j] == set1[i]:
                found = True
                break
        if not found:
            total += set2[j]

    return total


if __name__ == "__main__":
    set1 = [3, 1, 7, 9]
    set2 = [2, 4, 1, 9, 3]
    print("Sum of distinct elements:", sum_distinct(set1, set2))  
