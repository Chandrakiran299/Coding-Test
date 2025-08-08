def generate_series(a):
    count = a if a % 2 != 1 else a
    if a % 2 == 0:
        count = a - 1

    result = []
    for i in range(count):
        result.append(2 * i + 1)
    return result

a = int(input("Enter a number: "))
print(generate_series(a))
