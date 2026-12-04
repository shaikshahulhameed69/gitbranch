contacts = {}

def add_contact(name, phone):
    contacts[name] = phone
    print(f"Saved {name}.")

def view_contacts():
    if not contacts:
        print("No contacts saved.")
    else:
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

while True:
    action = input("\nChoose (add / view / quit): ").strip().lower()
    if action == "add":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        add_contact(name, phone)
    elif action == "view":
        view_contacts()
    elif action == "quit":
        break
    else:
        print("Invalid option.")
        x=15
        y=16
        z=17