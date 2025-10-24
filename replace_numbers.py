# Transform list - Even numbers → half, Odd numbers → double

def transform_numbers(numbers: list) -> list:
    transformed = []
    for num in numbers:
        if num % 2 == 0:
            transformed.append(num / 2)
        else:
            transformed.append(num * 2)
    return transformed


if __name__ == "__main__":
    numbers = [4, 7, 10, 13, 6]
    output = transform_numbers(numbers)
    print(f"Transformed List = {output}")
