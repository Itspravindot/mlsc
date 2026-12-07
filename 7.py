# EXPERIMENT 7: NEWTON'S METHOD FOR PRODUCTION COST OPTIMIZATION


# Function: f(x) = x² - 4x + 4
def f(x):
    return x**2 - 4 * x + 4


# First derivative
def df(x):
    return 2 * x - 4


# Second derivative
def ddf(x):
    return 2


# Initial value
x = 10

# Newton's Method
for i in range(10):
    x = x - df(x) / ddf(x)

print("Minimum value of x:", x)
print("Minimum value of function:", f(x))