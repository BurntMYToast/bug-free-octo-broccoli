
numbers2 = [2, 1 ,3]

numbers1 = [4, 6, 5]

result = map(lambda x, y: x + y, numbers1, numbers2)
print(list(result))

nums = [2, 2, 3, 4, 5]
def sq(n):
    return n + n
square = list(map(sq, nums))
print("Square of the numbers in list")
print(square)