"""class MLdataset:
    def __init__(self,data):
        self.__data=data

    def get_data(self):
        return self.__data.copy()

    def add_data(self,value):
        self.__data.append(value)

    def calculate_average(self):
        if not self.__data:
            raise ValueError("The list is empty. Cannot calculate average.")
        return sum(self.__data) / len(self.__data)

    def get_minimum(self):
        if not self.__data:
            raise ValueError("The list is empty. Cannot get minimum value.")
        return min(self.__data)
    
    def get_maximum(self):
            if not self.__data:
                raise ValueError("The list is empty. Cannot get maximum value.")
            return max(self.__data)

data= MLdataset([10, 10.5, 40, 100.40, 40.67])
data.add_data(50)

print(f"Average: {data.calculate_average()}")
print(f"Minimum: {data.get_minimum()}")
print(f"Maximum: {data.get_maximum()}")
print(data.get_data()) """


# Inheritance Example

class dataset: ## THe pareent classq
    def __init__(self,number):
        self.__number=number
    def get_data(self):
        return self.__number.copy()
    def get_size(self):
        return len(self.__number)
    
# Child class
class train_dataset(dataset):
    def __init__(self,number, label):
        super().__init__(number)
        self.__label=label

    def get_training_average(self):
        return sum(self.get_data()) / self.get_size()
    
class test_dataset(dataset):
    def __init__(self,number, label):
        super().__init__(number)
        self.__label=label

    def get_test_average(self):
        return sum(self.get_data()) / self.get_size()
    
training = train_dataset([10, 20, 30, 40, 50],"training")
testing = test_dataset([15, 25, 35, 45, 55],"testing")

print(training.get_training_average())
print(testing.get_test_average())   


# Polymorphism Example
class dataset:
    def process(self):
        pass

class TrainDataset(dataset):
    def process(self):
        print("Processing training dataset")

class TestDataset(dataset):
    def process(self):
        print("Processing testing dataset")

def run_pipepline(obj):
    obj.process()


train_dataset = TrainDataset()
test_dataset = TestDataset()
    
run_pipepline(train_dataset)
"""run_pipepline(test_dataset)"""
    