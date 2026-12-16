from itertools import groupby

# Function that encodes a string using run-length encoding
def encode(text):
    result = ''
    for symbol, group in groupby(text):
        count = len(list(group))
        if count > 1:
            result += str(count)
        result += symbol
    return result

# Read the string and print the encoded result
text = input()
print(encode(text))