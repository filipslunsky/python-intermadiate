from ex1 import is_divisible_by_3

while True:
    user_input = input("Enter number: ")
    try:
        user_input_int = int(user_input)
    except ValueError as e:
        print(e)
        continue
    if is_divisible_by_3(user_input_int):
        print("you pass")
        break
    else:
        print("try again")