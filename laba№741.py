import operator

# Dictionary of "building: height" pairs
buildings = {
    'Burj Khalifa': 828,
    'Shanghai Tower': 632,
    'Abraj Al Bait': 601
}

# Sort by value (height), descending
print(sorted(buildings.items(), key=operator.itemgetter(1), reverse=True))

# Sort by value (height), ascending
print(sorted(buildings.items(), key=operator.itemgetter(1)))

# Sort by key (name), ascending
print(sorted(buildings.items(), key=operator.itemgetter(0)))

# Sort by key (name), descending
print(sorted(buildings.items(), key=operator.itemgetter(0), reverse=True))