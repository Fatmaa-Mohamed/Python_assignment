def shopping_cart():
    exit=5
    choice=1
    while not (choice == exit):
        print('Shopping cart menu')
        print('1. Add item')
        print('2. Remove item')
        print('3. Update quantity')
        print('4. View cart')
        print('5. Exit')
        choice = int(input('Enter Your option: '))
        if choice == 1:
            add_item()
        elif choice == 2:
            remove_item()
        elif choice == 3:
            update_quantity()
        elif choice == 4:
            view_cart()
        elif choice == 5:
            print("Good Bye")
        else:
            print('please input a valid number (1-5)')
    
cart = {}

def add_item():
    while True:
        item_name = input("Enter item name: ")
        item_price = float(input('Enter item price: '))
        item_quantity = int(input('Enter item quantity: '))
        total_price = item_price * item_quantity
        cart[item_name] = {'item_price': item_price, 'item_quantity': item_quantity, 'total_price': total_price}
        cont = input('Do you want to add another item? (y/n) ').lower().strip()
     
        if cont in ['n', 'no']:
            print(f'Item/s have been added successfully')
            print(cart)
            break

def remove_item():
    item_name = input('Enter item name to remove.. ').lower().strip()
    if item_name in cart:
        confirm = input(f'Do you want to delete {item_name}? (y/n) ').lower().strip()
        if confirm in ['y', 'yes']:
            del cart[item_name]
            print(f'{item_name} has been deleted successfully!')
        elif confirm in ['n', 'no']:
            print('The operation was cancelled')
        else:
            print('Invalid option')
    elif item_name not in cart:
        print('Item not available in cart or wrong name')


def update_quantity():
    item_name = input('Enter item name to update quantity.. ').lower().strip()
    if item_name in cart:
        item_quantity = int(input('Enter new quantity: '))
        cart[item_name]['item_quantity'] = item_quantity
        cart[item_name]['total_price']=item_quantity*cart[item_name]['item_price']
        
    elif item_name not in cart:
        print('Item not available in cart or wrong name')
    print(cart)

def view_cart():
    sub_total = 0
    print('---------------Cart Summary---------------')
    print(f'{'Item name':20} {'item_quantity':20} {'item_price':20} {'total_price':20}')
    for item, data in cart.items():
        total_price = data['item_price'] * data['item_quantity']
        sub_total += total_price
        print(f'{item:20} {data['item_quantity']:20} ${data['item_price']:20} ${data['total_price']:20}')
    if sub_total > 100:
        discount = '10%'
        total = sub_total * 0.9
    else:
        total = sub_total
        discount = 0
    print('------------------------------------------')
    print(f'subtotal: ${sub_total}')
    print(f'Discount: {discount}')
    print(f'Total: {total}')

shopping_cart()