def all_substrings(s):
    substrings = []
    length = len(s)
    for i in range(length):
        for j in range(i + 1, length + 1):
            substrings.append(s[i:j])
    return substrings

print("Enter a string:")
input_string = input()
result = all_substrings(input_string)
print("All substrings are:")
for substring in result:
    print(substring)