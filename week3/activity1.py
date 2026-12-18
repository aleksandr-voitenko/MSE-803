numbers = [2, 4, 6, 8, 10]
n = len(numbers)

mean = sum(numbers) / n

sum_squared_diff = 0
for number in numbers:
    difference = number - mean
    sum_squared_diff += difference ** 2

population_variance = sum_squared_diff / n
sample_variance = sum_squared_diff / (n - 1)

print("Mean:", mean)
print("Population variance:", population_variance)
print("Sample variance:", sample_variance)