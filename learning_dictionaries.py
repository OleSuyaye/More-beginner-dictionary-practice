# Sorting a dictionary using keys
students = {"c": 100, "b": 78, "d": 92, "a": 94}
sorted_keys = (sorted(students))
sorted_students = {}
for key in sorted_keys:
    sorted_students[key] = students.get(key)
print(sorted_students)

# Getting the maximum value and minimum values

max_value = 0
min_value = students["c"]

for value in students.values():
    if value > max_value:
        max_value = value
    if value < min_value:
        min_value = value
print(max_value)
print(min_value)

# Getting the maximum value and minimum values (Corrected version)
values = list(students.values())

max_value = values[0]
min_value = values[0]

for value in values:
    if value > max_value:
        max_value = value
    if value < min_value:
        min_value = value

print(max_value)
print(min_value)

# Check if a dictionary is empty
if len(students) == 0:
    print("Dictionary is empty")
else:
    print("Dictionary is not empty")

# Combine Two Dictionaries by Adding Values

d1 = {'a': 100, 'b': 200, 'c':300}
d2 = {'a': 300, 'b': 200, 'd':400}

common_keys = {}
unique_keys = {}
d3 ={}
for i in d1:
    if i in d2:
        common_keys[i] = d1[i] + d2[i]
print(common_keys)
for i in d1:
    if i not in d2:
        unique_keys[i] = d1.get(i)

for i in d2:
    if i not in d1:
        unique_keys[i] = d2.get(i)
print(unique_keys)

d3.update(common_keys)
d3.update(unique_keys)

print(d3)

# Assigning values by sorting in a dictionary
d1 = {'a': 100, 'b': 200, 'c':300}

d1values = list(d1.values())

sorted_d1values = (sorted(d1values, reverse = True))
d1keys = list(d1.keys())
print(d1keys)

sorted_d1 ={}

for i in range (len(d1keys)):
    sorted_d1[d1keys[i]] = sorted_d1values[i]
print(sorted_d1)

# Sorting a dictionary by values
items = []

for i in d1:
    items.append([i, d1[i]])

print(items)

for i in range(len(items)):
    for j in range(i + 1, len(items)):
        if items[i][1] < items[j][1]:
            items[i], items[j] = items[j], items[i]
print(items)
sorted_d1 = {}

for item in items:
    sorted_d1[item[0]] = item[1]

print(sorted_d1)

# Create Dictionary with Keys 'x', 'y', 'z' and List Values
lvd ={}
x_values = []
y_values = []
z_values = []
for i in range(11,21):
    x_values.append(i)
print(x_values)

for i in range(21,31):
    y_values.append(i)
print(y_values)

for i in range(31,41):
    z_values.append(i)
print(z_values)

lvd["x"] = x_values
lvd["y"] = y_values
lvd["z"] = z_values

print(lvd)

print(lvd["x"][4])