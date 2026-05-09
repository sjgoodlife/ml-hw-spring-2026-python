class NumberCollection:
    def __init__(self):
        self.data = []

    def insert(self, number):
        self.data.append(number)

    def find(self, x):
        for i, num in enumerate(self.data):
            if num == x:
                return i + 1  # 1-based index
        return -1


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
