# DUPLICATE VALUES IN A LIST
List = [1, 2, 3, 4, 5, 4, 2, 3]
result = []
for i in list:
    if i not in result:
        result.append(i)
print("List after the removal of duplicate values:", result)
