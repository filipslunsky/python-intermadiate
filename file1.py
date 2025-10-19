my_list = ["apple", True, 21, 8.9, False, True, "cat", "dog", 57, 3.14]

def sort_lists(mixed_list):
    # string_list = [item for item in mixed_list if type(item) == str]
    # integer_list = [item for item in mixed_list if type(item) == int]
    # float_list = [item for item in mixed_list if type(item) == float]
    # boolean_list = [item for item in mixed_list if type(item) == bool]
    string_list = []
    integer_list = []
    float_list = []
    boolean_list = []

    # for item in mixed_list:
    for index in range(0, len(mixed_list) - 1):
        if type(mixed_list[index]) == str:
            string_list.append(mixed_list[index])
        elif type(mixed_list[index]) == int:
            integer_list.append(mixed_list[index])
        elif type(mixed_list[index]) == float:
            float_list.append(mixed_list[index])
        elif type(mixed_list[index]) == bool:
            boolean_list.append(mixed_list[index])
    return string_list, float_list, integer_list, boolean_list

result_tuple = sort_lists(my_list)

# string_list = result_tuple[0]
string_list, float_list, integer_list, boolean_list = result_tuple
# print(string_list)

time_stamp = "2025-10-01Z08:43:15"
date, time = time_stamp.split("Z")

print(date)
print(time)

