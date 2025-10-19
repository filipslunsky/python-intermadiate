def is_divisible(number, divider):
    return number % divider == 0

def get_dividers(number):
    return [divider for divider in range(1, number + 1) if is_divisible(number, divider)]

def is_prime(number):
    dividers = get_dividers(number)
    return len(dividers) == 2

def get_prime_numbers(number):
    if type(number) != int or number <= 1:
        return []
    
    return [num for num in range(2, number + 1) if is_prime(num)]
    
if __name__ == "__main__":
    test_is_divisible = is_divisible(7, 2) == False
    print(f"is_divisible test passed: {test_is_divisible}")
    print(get_prime_numbers(100000))