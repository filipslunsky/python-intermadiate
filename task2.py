def divide(a=1, b=1):
    '''This is my dividing func.'''
    if b == 0:
        print("Zero prohibited")
        return
    return a / b

if __name__ == "__main__":
    print(divide(5, 8))
    print(divide(8, 5))
    print(divide(a=4, b=5))
    print(divide(b=5, a=4))
    print(divide(2, 0))