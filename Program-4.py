def count_multiples(numbers):
    result = {}
    for divisor in range(1, 10):
        count = 0
        for num in numbers:
            if num % divisor == 0:
                count += 1
        result[divisor] = count
    return result


nums = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]
print(count_multiples(nums))
