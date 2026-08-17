def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    # Bug: division by zero if list is empty
    return total / len(numbers)

def main():
    data = []
    result = calculate_average(data)
    print(f"Average: {result}")

if __name__ == "__main__":
    main()
