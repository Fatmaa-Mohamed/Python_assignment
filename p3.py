def string_analyzer():
    input_string = input('Enter a string: ').lower()

    frequency = {}
    for char in input_string:
        if char not in " ":
            frequency[char] = frequency.get(char, 0) + 1
    
    max_freq = max(frequency.values())
    most_freq_char = [k for k, v in frequency.items() if v == max_freq]

    
    word_count = len(input_string.split())
    reversed_string = input_string[::-1]

    print(frequency)
    print(f'The most frequent char is {most_freq_char} with {max_freq} frequency')
    print(f'Word count: {word_count}')
    print(f'Reversed string: {reversed_string}')

    if input_string == reversed_string:
        print('This is a palindrome')
    else:
        print('Not a palindrome')
        
string_analyzer()