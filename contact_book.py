import json
import os

FILE_NAME="contacts.json"

def load_contact():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return{}
    
def save_contact(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact(contacts):
    name=input("Enter Name:")
    phone=input("Enter phone number:")

    contacts[name] = phone
    save_contact(contacts)

    print("contact add sucessfully")

def search_contact(contacts):
    name=input("Enter name to search:")
    if name in contacts:
        print("phone number:",contacts[name])

    else:
        print("contact not found!")

def delete_contact(contacts):
    name=input("Enter name to delete:")
    if name in contacts:
        del contacts[name]
        save_contact(contacts)
        print("contact deleted sucessfully")
    else:
        print("contact not found !")

def display_contacts(contacts):
    if not contacts:
        print("No Contacts Available.")
    else:
        print("\nContacts:")
        for name, phone in contacts.items():
            print(name, "-", phone)

contacts=load_contact()

while True:
    print("\n====contact book====")
    print("1.Add contact")
    print("2.search contact")
    print("3.Delete contact")
    print("4.display contact")
    print("5.Exit")

    choice=input("Enter your choice:")
    if choice == "1":
        add_contact(contacts)

    elif choice == "2":
        search_contact(contacts)

    elif choice == "3":
        delete_contact(contacts)

    elif choice == "4":
        display_contacts(contacts)

    elif choice == "5":
        print("Thank you!")
        break
    
    else:
        print("Invalid choice")

        # Project completed successfully
