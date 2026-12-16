import math

# List of all methods (functions) in the math module
for name in dir(math):
    if not name.startswith("__") and callable(getattr(math, name)):
        print(name)