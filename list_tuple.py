# Python 列表和元组

# 列表操作
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
numbers.insert(0, 0)
numbers.remove(3)
print(f"列表: {numbers}")

# 列表切片
print(f"切片 [1:4]: {numbers[1:4]}")

# 元组 - 不可变
point = (10, 20)
x, y = point
print(f"元组解包: x={x}, y={y}")

# 元组方法
print(f"元组索引: {point.index(10)}")
print(f"元组计数: {(1, 2, 2, 3).count(2)}")

# 列表推导式
squares = [x**2 for x in range(10)]
print(f"平方数: {squares}")

# 元组解包
a, b, c = (1, 2, 3)
print(f"解包: {a}, {b}, {c}")
