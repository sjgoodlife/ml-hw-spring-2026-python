import numpy as np
from sklearn.neighbors import KNeighborsRegressor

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

    X_train = np.zeros((N, 1))
    y_train = np.zeros(N)

    print(f"Enter {N} points (x then y):")
    for i in range(N):
        x = float(input(f"Point {i+1} - x: "))
        y = float(input(f"Point {i+1} - y: "))
        X_train[i] = x
        y_train[i] = y

    variance = np.var(y_train)
    print(f"\nVariance of labels (y): {variance}")

    query_x = float(input("\nEnter query X value: "))
    query_point = np.array([[query_x]])

    model = KNeighborsRegressor(n_neighbors=k)
    model.fit(X_train, y_train)

    prediction = model.predict(query_point)[0]

    print(f"\nPredicted Y for X={query_x} using k={k}: {prediction}")

if __name__ == "__main__":
    main()
