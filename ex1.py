def is_divisible_by_3(num):
    PI = 3.14
    return num % 3 == 0

result = is_divisible_by_3(8)

# print(result)



def is_even(num):
    # if num % 2 == 0:
    #     res = "Sude číslo."
    # else:
    #     res = "Liche číslo."
    
    res = "Sude číslo." if num % 2 == 0 else "Liche číslo."

    return res




my_list = []
for i in range(0, 10):
    if is_divisible_by_3(i):
        my_list.append(i)



my_efficient_list = [i for i in range(0, 10) if is_divisible_by_3(i)]

if __name__ == "__main__":
    print(is_even(5))
    print(my_list)
    print(my_efficient_list)
    print(is_divisible_by_3)
