import numpy as np
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score


def read_dataset(size):
    X = np.zeros((size, 1), dtype=float)
    y = np.zeros(size, dtype=int)

    for idx in range(size):
        val_x = float(input())
        val_y = int(input())

        if val_y < 0:
            print("Error: class labels must be non-negative integers")
            return None, None

        X[idx] = val_x
        y[idx] = val_y

    return X, y


def main():
    n_samples = int(input())
    if n_samples <= 0:
        print("Error: N must be a positive integer")
        return

    X_train, y_train = read_dataset(n_samples)
    if X_train is None:
        return

    m_samples = int(input())
    if m_samples <= 0:
        print("Error: M must be a positive integer")
        return

    X_test, y_test = read_dataset(m_samples)
    if X_test is None:
        return

    if n_samples < 2:
        print("Error: not enough training samples for hyperparameter search")
        return

    k_limit = min(10, n_samples)
    parameters = {"n_neighbors": list(range(1, k_limit + 1))}

    folds = min(5, n_samples)

    model = GridSearchCV(
        KNeighborsClassifier(),
        parameters,
        scoring="accuracy",
        cv=folds
    )

    model.fit(X_train, y_train)

    optimal_k = model.best_params_["n_neighbors"]
    best_knn = model.best_estimator_

    predictions = best_knn.predict(X_test)
    acc = accuracy_score(y_test, predictions)

    print(optimal_k)
    print(acc)


if __name__ == "__main__":
    main()
