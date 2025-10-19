def divide(num1:float, num2:float=1):
    '''This function returns difference in float'''
    if num2 == 0:
        return
    return num1 / num2

print(divide(5, 2))
print(divide(2, 5))

print(divide(num1=5, num2=8))
print(divide(num2 = 8, num1 = 5))
print(divide(5))

print(divide(6, 0))

