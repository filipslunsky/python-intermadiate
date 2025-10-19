PI = 3.14

def get_circle_area(radius):
    area = (radius **2) * PI   
    return area


# print(get_circle_area(5))

def is_divisible_by(num, div):
    # if num % div == 0:
    #     return "Je"
    # else:
    #     return "Není"
    return "Je" if num % div == 0 else "Není"
    
# print(is_divisible_by(13, 5))
# print(is_divisible_by(15, 5))


my_list = []
for num in range(1, 16):
    if num % 3 == 0:
        my_list.append(num)

print(my_list)

my_list_short = [num for num in range(1, 16) if num % 3 == 0]
print(my_list_short)