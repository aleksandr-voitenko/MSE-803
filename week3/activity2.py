import statistics
import numpy as np
import math

numbers1 = [6, 3, 3, 2, 2]
mean1 = statistics.mean(numbers1)
stddev1 = statistics.pstdev(numbers1)

print("mean1", mean1)
print("stddev1", stddev1)


numbers2 = [2, 4, 7, 9, 10]
mean2 = statistics.mean(numbers2)
stddev2 = statistics.stdev(numbers2)

print()
print("mean2", mean2)
print("stddev2", stddev2)

numbers3_1 = [1, 2, 1]
stddev3_1 = statistics.stdev(numbers3_1)

numbers3_2 = [1 + 4, 2 + 4, 1 + 4]
stddev3_2 = statistics.stdev(numbers3_2)

print()
print("stddev3_1", stddev3_1)
print("stddev3_2", stddev3_2)

# variant 1
height_np = np.array([174, 186, 165, 173, 180, 182, 175, 178, 163, 185])
np_height_mean = np.mean(height_np)
np_height_var = np.var(height_np)
np_height_stdev = np.std(height_np)

print()
print("np_height_mean", np_height_mean)
print("np_height_var", np_height_var)
print("np_height_stdev", np_height_stdev)

# variant 2
height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]

height_sum = sum(height)
height_mean = height_sum / len(height)

height_var = 0
for h in height:
    height_var += (h - height_mean) ** 2
height_var /= len(height)

height_stdev = math.sqrt(height_var)

print()
print("height_mean", height_mean)
print("height_var", height_var)
print("height_stdev", height_stdev)