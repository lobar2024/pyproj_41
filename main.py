def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = [[0]*p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                C[i][j] += A[i][k] * B[k][j]
    return C

def mat_add(A, B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def mat_transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]

def print_mat(M, label=""):
    if label: print(f"{label}:")
    for row in M:
        print(" ", row)

if __name__ == "__main__":
    A = [[1,2],[3,4]]
    B = [[5,6],[7,8]]

    print_mat(mat_mul(A, B),       "A x B")
    print_mat(mat_add(A, B),       "A + B")
    print_mat(mat_transpose(A),    "A transpoz")
