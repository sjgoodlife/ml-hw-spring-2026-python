import numpy as np

def knn_regression(X_train, y_train, query_x, k):

    distances = np.abs(X_train - query_x)
    nn_indices = np.argsort(distances)[:k]
    return np.mean(y_train[nn_indices])


def main():
    N = int(input("Enter N (number of points): "))
    if N <= 0:
        print("Error: N must be a positive integer.")
        return

    k = int(input("Enter k (number of neighbors): "))
    if k <= 0:
        print("Error: k must be a positive integer.")
        return

    if k > N:
        print("Error: k cannot be greater than N.")
        return

    X_train = np.zeros(N)
    Y_train = np.zeros(N)

    print(f"Enter {N} points (x then y):")
    for i in range(N):
        x = float(input(f"Point {i+1} - x: "))
        y = float(input(f"Point {i+1} - y: "))
        X_train[i] = x
        Y_train[i] = y

    query_x = float(input("Enter query X value: "))

    result = knn_regression(X_train, Y_train, query_x, k)

    print(f"\nPredicted Y for X={query_x} using k={k}: {result}")


if __name__ == "__main__":
    main()
