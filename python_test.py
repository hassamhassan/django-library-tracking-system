import random

numbers = [random.randint(1, 20) for i in range(10)]
print (numbers)

num_below_10_list_comp = [item for item in numbers if item < 10]
print(num_below_10_list_comp)

num_below_10_filter = list(filter(lambda x: x < 10, numbers))
print(num_below_10_filter)

