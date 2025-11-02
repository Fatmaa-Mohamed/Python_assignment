def contact_book_manager():
    while True:
        print('Welcome to book manager')
        print('1. Add new contact')
        print('2. View all contacts')
        print('3. Search contact by name')
        print('4. Delete contact')
        print('5. Update contact info')
        print('6. Exit')
        choice = input('6. Enter your choice (1-5): ')
        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search()
        elif choice == '4':
            delete_contact()
        elif choice == '5':
            update_contact()
        elif choice == '6':
            break
filename = "contacts.txt"
def add_contact():
    name = input('Enter contact name: ')
    phone = input('Enter contact number: ')
    email = input('Enter Email: ')
    with open(filename, "a") as f:
        f.write(f"{name},{phone},{email}\n")
    print("Contact Saved!")

def view_contacts():
    print("-----------------All contacts-----------------")
    with open(filename, "r") as f:
        for i, line in enumerate(f, start = 1):
            name, phone, email = line.strip().split(",")
            print(f"{i}. {name} | {phone} | {email}")

def search():
    pass

def delete_contact():
    pass

def update_contact():
    pass

contact_book_manager()