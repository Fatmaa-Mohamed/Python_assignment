def list_of_numbers():
    numbers = list(map(int, input('Enter numbers separated by spaces ').split()))
    sum_numbers = sum(numbers)
    avg_numbers = sum(numbers) / len(numbers)
    no_duplicates = set(numbers)
    sorted_list = sorted(no_duplicates)
    desc_list = sorted(no_duplicates, reverse=True)
    even_list = [num for num in no_duplicates if num % 2 == 0]
    odd_list = [num for num in no_duplicates if num % 2 != 0]

    print(f'Original list: {numbers}')
    print(f'Sum: {sum_numbers}')
    print(f'Average: {avg_numbers}')
    print(f'Removed duplicates: {no_duplicates}')
    print(f'sorted DESC: {desc_list}')
    print(f'Sorted ASC: {sorted_list}')
    print(f'Even numbers: {even_list}')
    print(f'Odd numbers: {odd_list}')

list_of_numbers()
