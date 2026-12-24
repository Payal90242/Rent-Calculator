import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if not os.path.exists(FILE_NAME):
        return {}
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}


def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Naam enter karo: ").strip()
    if not name:
        print("Naam khali nahi ho sakta.")
        return
    if name in contacts:
        print("Yeh contact pehle se save hai. Update option use karo.")
        return

    phone = input("Phone number enter karo: ").strip()
    email = input("Email enter karo (optional): ").strip()

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"'{name}' save ho gaya!")


def view_contacts(contacts):
    if not contacts:
        print("Abhi koi contact save nahi hai.")
        return

    print("\n--- Saved Contacts ---")
    for name, info in sorted(contacts.items()):
        email_text = info["email"] if info["email"] else "-"
        print(f"Naam: {name} | Phone: {info['phone']} | Email: {email_text}")


def search_contact(contacts):
    query = input("Search karne ke liye naam ya number likho: ").strip().lower()
    matches = [
        (name, info)
        for name, info in contacts.items()
        if query in name.lower() or query in info["phone"]
    ]

    if not matches:
        print("Koi matching contact nahi mila.")
        return

    print("\n--- Search Results ---")
    for name, info in matches:
        email_text = info["email"] if info["email"] else "-"
        print(f"Naam: {name} | Phone: {info['phone']} | Email: {email_text}")


def update_contact(contacts):
    name = input("Kis contact ko update karna hai (exact naam): ").strip()
    if name not in contacts:
        print("Contact nahi mila.")
        return

    current = contacts[name]
    new_phone = input(f"Naya phone ({current['phone']} rakhne ke liye Enter dabao): ").strip()
    new_email = input(f"Naya email ({current['email'] or '-'} rakhne ke liye Enter dabao): ").strip()

    if new_phone:
        current["phone"] = new_phone
    if new_email:
        current["email"] = new_email

    save_contacts(contacts)
    print(f"'{name}' update ho gaya!")


def delete_contact(contacts):
    name = input("Kis contact ko delete karna hai (exact naam): ").strip()
    if name not in contacts:
        print("Contact nahi mila.")
        return

    del contacts[name]
    save_contacts(contacts)
    print(f"'{name}' delete ho gaya!")


def main():
    contacts = load_contacts()

    while True:
        print("\n=== Contact Book ===")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Option chuno (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Galat option. 1 se 6 ke beech number daalo.")


if __name__ == "__main__":
    main()
