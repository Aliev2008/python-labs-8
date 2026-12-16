import os

# Function that prints the size of a file in bytes
def print_size(name):
    if not os.path.isfile(name):
        raise TypeError('not file')
    print(name, os.path.getsize(name), 'Bytes')

# Make the program's folder the current directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Read three file names
names = [input() for _ in range(3)]

# Check each file and handle the exception
for name in names:
    try:
        print_size(name)
    except TypeError as error:
        print('TypeError:', error)