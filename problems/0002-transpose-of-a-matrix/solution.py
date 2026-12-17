def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    if (len(a)<1):
        return a

    ans = []
    for i in range(len(a[0])):
        c = []
        for j in range(len(a)):
            c.append(a[j][i])
        ans.append(c)

    # Your code here
    return ans