"""CodSoft Task 5: Contact book with JSON file storage."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("contacts.json")
FIELDS = ("name", "phone", "email", "address")

def load_contacts():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read contacts file. Starting empty.")
    return []

def save_contacts(contacts):
    DATA_FILE.write_text(json.dumps(contacts, indent=4), encoding="utf-8")

def display_contact(contact, number=None):
    prefix = f"{number}. " if number is not None else ""
    print(f"{prefix}{contact['name']} | Phone: {contact['phone']}")
    print(f"   Email: {contact['email']} | Address: {contact['address']}")

def add_contact(contacts):
    contact = {field: input(f"Enter {field}: ").strip() for field in FIELDS}
    if not contact["name"] or not contact["phone"]:
        print("Name and phone number are required.")
        return
    contacts.append(contact)
    save_contacts(contacts)
    print("Contact saved.")

def list_contacts(contacts):
    if not contacts:
        print("No contacts saved.")
        return
    print("\n===== CONTACTS =====")
    for number, contact in enumerate(contacts, start=1):
        display_contact(contact, number)

def find_matches(contacts, query):
    query = query.casefold()
    return [
        (index, contact)
        for index, contact in enumerate(contacts)
        if query in contact["name"].casefold()
        or query in contact["phone"].casefold()
    ]

def search_contact(contacts):
    query = input("Search by name or phone: ").strip()
    matches = find_matches(contacts, query)
    if not matches:
        print("No matching contacts found.")
    else:
        for index, contact in matches:
            display_contact(contact, index + 1)

def update_contact(contacts):
    list_contacts(contacts)
    try:
        number = int(input("Contact number to update: "))
        if not 1 <= number <= len(contacts):
            print("Invalid contact number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    contact = contacts[number - 1]
    print("Press Enter to keep the current value.")
    for field in FIELDS:
        new_value = input(f"{field.title()} [{contact[field]}]: ").strip()
        if new_value:
            contact[field] = new_value
    if not contact["name"] or not contact["phone"]:
        print("Name and phone number cannot be empty; update cancelled.")
        return
    save_contacts(contacts)
    print("Contact updated.")

def delete_contact(contacts):
    list_contacts(contacts)
    try:
        number = int(input("Contact number to delete: "))
        if not 1 <= number <= len(contacts):
            print("Invalid contact number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    removed = contacts.pop(number - 1)
    save_contacts(contacts)
    print(f"Deleted contact: {removed['name']}")

def main():
    contacts = load_contacts()
    actions = {
        "1": add_contact,
        "2": list_contacts,
        "3": search_contact,
        "4": update_contact,
        "5": delete_contact,
    }
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add contact\n2. View all contacts\n3. Search contact")
        print("4. Update contact\n5. Delete contact\n6. Exit")
        choice = input("Choose an option (1-6): ").strip()
        if choice in actions:
            actions[choice](contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1 to 6.")

if __name__ == "__main__":
    main()
