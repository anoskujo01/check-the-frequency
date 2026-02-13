from collections import Counter
test_dict = {'a': 1, 'b': 2, 'c': 1, 'd': 3, 'e': 2}
frequency = Counter(test_dict.values())
print(frequency) 
print(frequency[2]) 
