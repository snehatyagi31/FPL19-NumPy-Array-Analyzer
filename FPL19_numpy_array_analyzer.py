import numpy as np

n = int(input())
values = list(map(int, input().split()))

arr = np.array(values)

print("Maximum:", arr.max())
print("Minimum:", arr.min())
print("Mean: {:.2f}".format(arr.mean()))

print("Elements at indices 1, 3, 5, ...:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)
