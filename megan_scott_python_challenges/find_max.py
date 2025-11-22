def find_max(numbers):
    try:
        if not isinstance(numbers, list):
            return "Error: input must be a list"    
        
        if len(numbers) == 0:
            return "Error: the list is empty"

        for item in numbers:
            if not isinstance(item, (int, float)):
                return f"Error: {item} is not a number"

        current_max = numbers[0]
        for num in numbers:
            if num > current_max:
                current_max = num
        return current_max
    except Exception as e:
        return f"An error occurred: {e}"
    
print(find_max([303, 8, 99, 0]))
print(find_max([-8, -4, -11, -1]))
print(find_max([1, 2, 3, None, 5,]))
print(find_max([88]))
print(find_max([]))
print(find_max("hello"))