#imports libraries
import time, random, matplotlib

#creates datasets
def datasets(length):
    dataset = [i for i in range(1,length+1)]
    return dataset

dataset1 = datasets(100)
dataset2 = datasets(1_000)
dataset3 = datasets(10_000)
dataset4 = datasets(100_000)
dataset5 = datasets(1_000_000)

#linear search algorithm
def linear_search(dataset, target):
    for element in dataset:
        if element == target:
            return True
    return False

#binary search algorithm
def binary_search(dataset, target, maximum, minimum):
    if maximum >= minimum:
        midpoint = (maximum-minimum)//2
        if dataset[midpoint] == target:
            return True
        elif dataset[midpoint] < target:
            return binary_search(dataset, target, maximum, midpoint+1)
        else:
            return binary_search(dataset, target, midpoint-1, minimum)
    else:
        return False

#finds duration of algorithms
def durations(dataset):
    target = random.randint(1,len(dataset))

    linear_start_time = time.time()
    linear_search(dataset, target)
    linear_end_time = time.time()

    binary_start_time = time.time()
    binary_search(dataset, target, 0, len(dataset))
    binary_end_time = time.time()

    linear_duration = linear_end_time-linear_start_time
    binary_duration = binary_end_time-binary_start_time

    print(f"Linear Search Duration: {linear_duration} seconds")
    print(f"Binary Search Duration: {binary_duration} seconds")

    if linear_duration < binary_duration:
        print("Linear Search is Faster")
    elif binary_duration < linear_duration:
        print("Binary Search is Faster")
    else:
        print("Both Search Algorithms are the same speed")

    return target

#main
def outputs(dataset):
    target = durations(dataset)
    print(f"Target: {target}")

def terminal(dataset, message):
    print(message)
    outputs(dataset)

terminal(dataset1,"----------100 Items---------")
terminal(dataset2,"----------1,000 Items---------")
terminal(dataset3,"----------10,000 Items---------")
terminal(dataset4,"----------100,000 Items---------")
terminal(dataset5,"----------1,000,000 Items---------")