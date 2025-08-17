import numpy as np

# Define the function
def f(x):
    return np.tan(np.sin(np.sin(x)))

# Evaluate the function at the boundary points for sin(sin(x)) range [-0.841, 0.841]
min_value = f(-0.841)  # min sin(sin(x))
max_value = f(0.841)   # max sin(sin(x))

print(f"Minimum value: {min_value}")
print(f"Maximum value: {max_value}")
