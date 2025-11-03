def input_matrix(name):
    while True:
        try:
            rows = int(input(f"Enter number of rows for {name}: ").strip())
            cols = int(input(f"Enter number of columns for {name}: ").strip())
            if rows <= 0 or cols <= 0:
                print("Rows and columns must be positive integers. Try again.")
                continue
            break
        except ValueError:
            print("Please enter valid integers for rows and columns.")

    print(f"Enter elements of {name} row by row (space-separated):")
    matrix = []
    for i in range(rows):
        while True:
            raw = input(f"Row {i+1}: ").strip()
            parts = raw.split()
            if len(parts) != cols:
                print(f"Please enter exactly {cols} numbers.")
                continue
            try:
                row = [float(x) for x in parts]
                matrix.append(row)
                break
            except ValueError:
                print("Please enter valid numbers (integers or floats).")
    return matrix


def multiply_matrices(A, B):
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])

    if cols_A != rows_B:
        raise ValueError("Matrix multiplication not possible: columns of A must equal rows of B.")

    # initialize result with zeros
    result = [[0.0 for _ in range(cols_B)] for _ in range(rows_A)]

    for i in range(rows_A):
        for j in range(cols_B):
            s = 0.0
            for k in range(cols_A):
                s += A[i][k] * B[k][j]
            result[i][j] = s
    return result


def print_matrix(M, fmt="{:8.2f}"):
    for row in M:
        print(" ".join(fmt.format(x) for x in row))


if __name__ == "__main__":
    try:
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        C = multiply_matrices(A, B)
        print("\nResultant Matrix (A × B):")
        print_matrix(C)
    except ValueError as e:
        print("Error:", e)
