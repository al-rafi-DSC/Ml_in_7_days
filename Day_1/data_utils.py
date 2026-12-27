"""Function 1: calculate_average()

Requirements:
- Accept a list of numbers.
- Calculate the average.
- Return the result.
- Raise a ValueError if the list is empty. """


from statistics import median


def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("The list is empty. Cannot calculate average.")
    return sum(numbers) / len(numbers)

a= [10,10.5, 40, 100.40, 40.67]

try:
    average=calculate_average(a)
    print(f"THis is the average of the list {average}")
except ValueError as e:
    print(f"Error: {e}")



""" Function 2: get_dataset_info()

Requirements:
- Accept a list of numbers.
- Return the following:
  - Number of samples.
  - Minimum value.
  - Maximum value.
  - Average value. """

def get_dataset_info(numbers: list[float]) -> dict[str ,int | float]: 
    if not numbers:
        raise ValueError("Thse list is empty. Cannot get dataset info.")

    return {
        "sample_number": len(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "median": median(numbers),
        "average": calculate_average(numbers)
    }

data= [10, 10.5, 40, 100.40, 40.67]

info=get_dataset_info(data)
print(f"Dataset Info: {info}")



def normalize_data(numbers: list[float]) -> list[float]:
    if not numbers:
        raise ValueError("The list is empty. Cannot normalize data.")
    
    min_value = min(numbers)
    max_value = max(numbers)

    if min_value == max_value:
        raise ValueError("The values are identical, Change it")
    return [
        round((x - min_value) /(max_value - min_value), 4)
        for x in numbers
        ]

df= [10, 10.5, 40, 100.40, 40.67]

print(f"Normalized data: {list(normalize_data(df))}")


def test_normalize_empty_data():
    try:
        normalize_data([])
    except ValueError:
        print("Test passed!")

    else:
        print("Test failed!")
test_normalize_empty_data()