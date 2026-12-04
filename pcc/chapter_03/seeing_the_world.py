locations = ['New York', 'Melbourne', 'Copenhagen', 'Bergen', 'Stavanger']
print(f'Places I would love to visit: {locations}\n')

# Sorted list without modifying the original one
locations_sorted = sorted(locations)
print(f'Sorted list: {locations_sorted}')
print(f'Original list: {locations}\n')

# Sorted list in rever order
locations_sorted = sorted(locations, reverse=True)
print(f'Reverse list: {locations_sorted}')
print(f'Original list: {locations}\n')

locations.reverse()
print(f'Reversed original list: {locations}\n')
# Interesting how sorted(locations, reverse=True) != locations.reverse()

locations.reverse()
print(f'List back to its original order: {locations}\n')

locations.sort()
print(f'Original list in alpahbetical order: {locations}\n')

locations.sort(reverse=True)
print(f'Original list in reverse alpahbetical order: {locations}')
