def generate_odd_numbers(a):
    result = []
    for i in range(a):
        result.append(2 * i + 1)
    return result

a = int(input("Enter a number: "))
print(generate_odd_numbers(a))