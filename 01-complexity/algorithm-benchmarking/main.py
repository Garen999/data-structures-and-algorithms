#imports libraries
import time, random, statistics, matplotlib.pyplot as plt

#lists
dataset_lengths = [100, 1_000, 10_000, 100_000, 1_000_000]
datasets = []
linear_durations = []
binary_durations = []

#creates datasets
def create_dataset(length):
    dataset = [i for i in range(1,length+1)]
    return dataset

for dataset_length in dataset_lengths:
    datasets.append(create_dataset(dataset_length))

#linear search algorithm
def linear_search(dataset, target):
    for element in dataset:
        if element == target:
            return True
    return False

#binary search algorithm
def binary_search(dataset, target, maximum, minimum):
    if maximum >= minimum:
        midpoint = (maximum+minimum)//2
        if dataset[midpoint] == target:
            return True
        elif dataset[midpoint] < target:
            return binary_search(dataset, target, maximum, midpoint+1)
        else:
            return binary_search(dataset, target, midpoint-1, minimum)
    else:
        return False

#finds duration of algorithms
def calculate_duration(dataset):
    target = random.randint(1,len(dataset))

    linear_start_time = time.perf_counter()
    linear_search(dataset, target)
    linear_end_time = time.perf_counter()

    binary_start_time = time.perf_counter()
    binary_search(dataset, target, len(dataset)-1, 0)
    binary_end_time = time.perf_counter()

    return linear_end_time-linear_start_time, binary_end_time-binary_start_time

#finds median duration of algorithm tests
def calculate_median_duration(dataset):
    tests = [calculate_duration(dataset) for _ in range(99)]
    return statistics.median(test[0] for test in tests), statistics.median(test[1] for test in tests)

#creates lists for graph axes
for dataset in datasets:
    linear_duration, binary_duration = calculate_median_duration(dataset)
    linear_durations.append(linear_duration)
    binary_durations.append(binary_duration)

#plots graph of algorithm duration against dataset lengths
plt.loglog(dataset_lengths, linear_durations)
plt.loglog(dataset_lengths, binary_durations)

#labels graph
plt.title("Search Algorithm Time Complexity")
plt.xlabel("Dataset Length")
plt.ylabel("Algorithm Duration (seconds)")
plt.legend(["Linear","Binary"])

#displays graph
plt.show()