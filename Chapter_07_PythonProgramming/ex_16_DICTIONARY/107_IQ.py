# Frequency of Characters in a String
# Write a program to count the frequency
# of each character in a given string.

string = "automation"
# Expected counts for each character in order of first appearance
# {'a': 2, 'u': 1, 't': 2, 'o': 2, 'm': 1, 'i': 1, 'n': 1}

char_count = {}
print("char_count before loop:", char_count)

for char in string:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

print("char_count after loop:", char_count)

