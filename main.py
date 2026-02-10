# nums = [3, -1, 0, 7, -5, 0, 12, -8]
# nums = [x for x in nums if x != 0]
# nums.sort()
# print(nums)


# scores = [10, 20, 30, 40, 50]
# copy_scores = scores.copy()
# copy_scores.remove(min(copy_scores))
# copy_scores.remove(max(copy_scores))
# copy_scores.sort()

# print("copy:", copy_scores)
# print("original:", scores)


# items = ["apple", "banana", "apple", "orange", "banana", "apple"]

# most_item = items[0]
# most_count = items.count(most_item)

# for x in items:
#     c = items.count(x)
#     if c > most_count:
#         most_item = x
#         most_count = c

# print(most_item, most_count)


# nums = [10, 3, 25, 7, 14, 9, 2]

# even_nums = [x for x in nums if x % 2 == 0]
# odd_nums  = [x for x in nums if x % 2 != 0]

# even_nums.sort()
# odd_nums.sort()

# print("even:", even_nums)
# print("odd:", odd_nums)


# queue = ["Alex", "Bob", "Kate"]
# queue.append("Arman")
# queue.pop(0)
# print(queue)


# nums = [4, 7, 1, 9, 7, 3]
# i = nums.index(7)
# nums[i] = 0
# print(nums)


# nums = [1, 2, 3, 4, 5]
# nums.reverse()
# print(nums)


numbers = [3, 8, 5, 12, 7, 10]


total = 0
for n in numbers:
    if n % 2 == 0:
        total += n   

print("Сумма чётных:", total)


products = {
    "Телефон": 120000,
    "Ноутбук": 350000,
    "Мышка": 7000
}

max_product = max(products, key=products.get)

print("Самый дорогой:", max_product)
print("Цена:", products[max_product])


grades = [5, 12 , 9, 14, 10, 7]

count = 0
for g in grades:
    if g>=10:
        count += 1

print("Количество:", count)

student = {
    "имя": "Арман",
    "возраст": 18,
    "класс": "11A",
    "средний_балл": 4.7
}

print(student)
print("имя:", student["имя"])



nums = input("Введи чисто через пробел: ").split()


nums = [int(n) for n in nums]

print("Список:", nums)
print("Количество:", len(nums))
print("Сумма:", sum(nums))
print("Среднее:", sum(nums) / len(nums))