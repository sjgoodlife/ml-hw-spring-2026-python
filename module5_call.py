from module5_mod import NumberCollection


def main():
    n = int(input("Enter N: "))

    collection = NumberCollection()

    print(f"Enter {n} numbers:")
    for _ in range(n):
        num = int(input())
        collection.insert(num)

    x = int(input("Enter X: "))

    result = collection.find(x)
    print(result)


if __name__ == "__main__":
    main()
