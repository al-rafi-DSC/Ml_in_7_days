class MLDataset:
    def __init__(self,numbers):
        self.numbers=numbers

    def calculate_average(self):
        if not self.numbers:
            raise ValueError("The list is empty. Cannot calculate average.")
        return sum(self.numbers) / len(self.numbers)

    def get_maximum(self):
        return max(self.numbers)
    
    def add_data(self,value):
        self.numbers.append(value)

data= MLDataset([10, 10.5, 40, 100.40, 40.67])
data.add_data(50)

print(f"Average: {data.calculate_average()}")
print(data.numbers)