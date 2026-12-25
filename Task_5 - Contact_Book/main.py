# CODSOFT TASK 5 - CONTACT BOOK

import json
import os

def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

FILE_NAME = "contacts.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        contacts = json.load(file)
else:
    contacts = {}

def add_contact():
    print("\n===== ADD CONTACT =====")

    name = input("Enter Name: ")

    phone = (input("Enter Phone Number: "))
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }

    print("\nContact Added Successfully!")
    save_contacts()


def view_contacts():
    print("\n===== CONTACT LIST =====")

    if not contacts:
        print("No Contacts Found!")

    else:
        for name, details in contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            print("Address:", details["address"])

def search_contact():
    print("\n===== SEARCH CONTACT =====")

    name = input("Enter contact name to search: ")

    if name in contacts:
        print("\nContact Found!")
        print("Name:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
        print("Address:", contacts[name]["address"])


    else:
        print("\nContact Not Found!")

def update_contact():
    print("\n===== UPDATE CONTACT =====")

    name = input("Enter contact name to update: ")

    if name in contacts:

        print("\nContact Found!")

        phone = (input("Enter new phone number: "))
        email = input("Enter new email: ")
        address = input("Enter new address: ")

        contacts[name]["phone"] = phone
        contacts[name]["email"] = email
        contacts[name]["address"] = address

        print("\nContact Updated Successfully!")
        save_contacts()

    else:
        print("\nContact Not Found!")

def delete_contact():
    print("\n===== DELETE CONTACT =====")

    name = input("Enter contact name to delete: ")

    if name in contacts:
        del contacts[name]

        print("\nContact Deleted Successfully!")
        save_contacts()

    else:
        print("\nContact Not Found!")


print("===== CONTACT BOOK =====")

while True:

    print("\nContact Book Menu")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()
        
    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()
        
    elif choice == "6":
        print("\nThank you for using Contact Book!")
        break

    else:
        print("\nInvalid choice! Please select between 1 and 6.")