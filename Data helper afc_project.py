class DailyData:
    def __init__(self):
        self.values = [10, 20, 30, 40, 50]

    def display(self):
        for i, value in enumerate(self.values):
            print(i, value)

    def search(self, number):
        for i, value in enumerate(self.values):
            if value == number:
                print("Found at index", i)

    def __del__(self):
        print("Object removed")

data = DailyData()
data.display()
data.search(50)
del data