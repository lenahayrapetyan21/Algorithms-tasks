def single2(numbers):
    result = 0
    for i in range(32):
        count = 0
        for number in numbers:
            if (number >> i) & 1:
                count += 1
        if count % 3 != 0:
            result = result | (1 << i)
    if result >= 2**31:
        result = result - 2**32
    return result
numbers = [7, 5, 7, 9, 5, 7, 5]
print(single2(numbers))
