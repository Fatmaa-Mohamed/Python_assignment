def validate_input(user_value):
    try:
        number = float(user_value)
        return True
    except ValueError:
        return False

def temp_converter():
    temp = float(input('Enter a number: '))
    if validate_input(temp):
        print('1. Celsius to Fahrenheit')
        print('2. Fahrenheit to Celsius')
        print('3. Celsius to Kelvin')
        print('4. Kelvin to Celsius')
        choice = input('Choose conversion (1-4): ')
        if choice == '1':
            F = (temp * 9/5) + 32
            print(F)
        elif choice == '2':
            C = (temp - 32) * 5/9
            print(C)
        elif choice == '3':
            K = temp + 237.15
            print(K)
        elif choice == '4':
            C = temp - 273.15
            print(C)
        else:
            print('Invalid input please try again') 
    else:
        print('Invalid number please try again')
temp_converter()