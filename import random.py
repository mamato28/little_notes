import random
from collections import Counter
import matplotlib.pyplot as plt

numbers = [random.randint(30, 300) for _ in range(100)]
counts = Counter(numbers)

x = sorted(counts.keys())
y = [counts[val] for val in x]

plt.figure()
plt.bar(x, y)
plt.xlabel("Random Number (30–300)")
plt.ylabel("Frequency")
plt.title("Distribution (1000 Runs)")
plt.show()
