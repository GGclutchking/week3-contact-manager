import json
import re

contacts = {}

# -------------------------
# VALIDATION FUNCTIONS
# -------------------------

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# -------------------------
# ADD CONTACT
# -------------------------

def add_contact():

    name = input("Enter Name: ")

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ")

    if not validate_phone(phone):
        print("Invalid Phone Number!")
        return

    email = input("Enter Email: ")

    if email and not validate_email(email):
        print("Invalid Email!")
        return

    address = input("Enter Address: ")

    group = input("Enter Group (Friends/Family/Work): ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }

    print("Contact Added Successfully!")

# -------------------------
# SEARCH CONTACT
# -------------------------

def search_contact():

    search = input("Enter Name to Search: ").lower()

    found = False

    for name, data in contacts.items():

        if search in name.lower():

            print("\nName:", name)
            print("Phone:", data["phone"])
            print("Email:", data["email"])
            print("Address:", data["address"])
            print("Group:", data["group"])

            found = True

    if not found:
        print("No Contact Found!")

# -------------------------
# UPDATE CONTACT
# -------------------------

def update_contact():

    name = input("Enter Name to Update: ")

    if name not in contacts:
        print("Contact Not Found!")
        return

    phone = input("New Phone: ")
    email = input("New Email: ")
    address = input("New Address: ")
    group = input("New Group: ")

    contacts[name]["phone"] = phone
    contacts[name]["email"] = email
    contacts[name]["address"] = address
    contacts[name]["group"] = group

    print("Contact Updated Successfully!")

# -------------------------
# DELETE CONTACT
# -------------------------

def delete_contact():

    name = input("Enter Name to Delete: ")

    if name in contacts:

        del contacts[name]

        print("Contact Deleted!")

    else:
        print("Contact Not Found!")

# -------------------------
# VIEW ALL CONTACTS
# -------------------------

def view_contacts():

    if not contacts:
        print("No Contacts Available!")
        return

    for name, data in contacts.items():

        print("\n-------------------")
        print("Name:", name)
        print("Phone:", data["phone"])
        print("Email:", data["email"])
        print("Address:", data["address"])
        print("Group:", data["group"])

# -------------------------
# SAVE CONTACTS
# -------------------------

def save_contacts():

    with open("contacts_data.json", "w") as file:

        json.dump(contacts, file, indent=4)

# -------------------------
# LOAD CONTACTS
# -------------------------

def load_contacts():

    global contacts

    try:

        with open("contacts_data.json", "r") as file:

            contacts = json.load(file)

    except FileNotFoundError:

        contacts = {}

# -------------------------
# STATISTICS
# -------------------------

def statistics():

    print("\nTotal Contacts:", len(contacts))

# -------------------------
# MAIN PROGRAM
# -------------------------

def main():

    load_contacts()

    while True:

        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Statistics")
        print("7. Save Contacts")
        print("8. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":

            add_contact()

        elif choice == "2":

            search_contact()

        elif choice == "3":

            update_contact()

        elif choice == "4":

            delete_contact()

        elif choice == "5":

            view_contacts()

        elif choice == "6":

            statistics()

        elif choice == "7":

            save_contacts()

            print("Contacts Saved!")

        elif choice == "8":

            save_contacts()

            print("Goodbye!")

            break

        else:

            print("Invalid Choice!")

main()