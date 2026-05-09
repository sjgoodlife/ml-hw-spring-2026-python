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
