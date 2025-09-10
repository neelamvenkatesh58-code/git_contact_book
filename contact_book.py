#!/usr/bin/env python3
"""
Simple Contact Book that saves to a JSON file.
Features:
- Add, list, view, edit, delete contacts
- Search by name, phone, or email
- Saves automatically to contacts.json in the same folder
- Simple CSV export

Usage: Run this file with Python 3: python contact_book.py
"""

import json
import os
import csv
from typing import Dict, List, Optional

FILE_NAME = "contacts.json"


def load_contacts() -> List[Dict]:
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: could not read contacts file or file is corrupt — starting with an empty list.")
        return []


def save_contacts(contacts: List[Dict]) -> None:
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2, ensure_ascii=False)


def generate_id(contacts: List[Dict]) -> int:
    if not contacts:
        return 1
    existing_ids = [c.get("id", 0) for c in contacts]
    return max(existing_ids) + 1


def find_contact_index(contacts: List[Dict], contact_id: int) -> Optional[int]:
    for i, c in enumerate(contacts):
        if c.get("id") == contact_id:
            return i
    return None


def add_contact(contacts: List[Dict]) -> None:
    print("-- Add Contact --")
    name = input("Name: ").strip()
    if not name:
        print("Name is required. Cancelled.")
        return
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()
    notes = input("Notes: ").strip()

    contact = {
        "id": generate_id(contacts),
        "name": name,
        "phone": phone,
        "email": email,
        "address": address,
        "notes": notes,
    }
    contacts.append(contact)
    save_contacts(contacts)
    print(f"Contact '{name}' added (id={contact['id']}).")


def list_contacts(contacts: List[Dict], contact=None) -> None:
    if not contacts:
        print("No contacts found.")
        return
    print("-- Contacts --")
    for c in contacts:
        print(f"[{c['id']}] {c['name']} — {c.get('phone', '')} {('<' + c['email'] + '>') if c.get('email') else ''}")

        #  print(
        #     f"{contact['id']} | {contact['name']} | {contact['phone']} | {contact['email']} ) : if c.get('email') else '---')


def view_contact(contacts: List[Dict]) -> None:
    try:
        cid = int(input("Enter contact id to view: "))
    except ValueError:
        print("Invalid id.")
        return
    idx = find_contact_index(contacts, cid)
    if idx is None:
        print("Contact not found.")
        return
    c = contacts[idx]
    print("-- Contact Details --")
    for k, v in c.items():
        print(f"{k.capitalize()}: {v}")


def edit_contact(contacts: List[Dict]) -> None:
    try:
        cid = int(input("Enter contact id to edit: "))
    except ValueError:
        print("Invalid id.")
        return
    idx = find_contact_index(contacts, cid)
    if idx is None:
        print("Contact not found.")
        return
    c = contacts[idx]
    print("Leave blank and press Enter to keep current value.")
    name = input(f"Name [{c.get('name', '')}]: ").strip() or c.get('name')
    phone = input(f"Phone [{c.get('phone', '')}]: ").strip() or c.get('phone')
    email = input(f"Email [{c.get('email', '')}]: ").strip() or c.get('email')
    address = input(f"Address [{c.get('address', '')}]: ").strip() or c.get('address')
    notes = input(f"Notes [{c.get('notes', '')}]: ").strip() or c.get('notes')

    c.update({"name": name, "phone": phone, "email": email, "address": address, "notes": notes})
    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts: List[Dict]) -> None:
    try:
        cid = int(input("Enter contact id to delete: "))
    except ValueError:
        print("Invalid id.")
        return
    idx = find_contact_index(contacts, cid)
    if idx is None:
        print("Contact not found.")
        return
    c = contacts.pop(idx)
    save_contacts(contacts)
    print(f"Deleted contact '{c.get('name')}'.")


def search_contacts(contacts: List[Dict]) -> None:
    q = input("Search by name/phone/email: ").strip().lower()
    if not q:
        print("Empty query.")
        return
    results = []
    for c in contacts:
        if q in (c.get("name", "") or "").lower() or q in (c.get("phone", "") or "").lower() or q in (
                c.get("email", "") or "").lower():
            results.append(c)
    if not results:
        print("No matches.")
        return
    print(f"Found {len(results)} match(es):")
    for c in results:
        print(f"[{c['id']}] {c['name']} — {c.get('phone', '')}")


def export_csv(contacts: List[Dict]) -> None:
    if not contacts:
        print("No contacts to export.")
        return
    fname = input("Enter CSV filename (default: contacts_export.csv): ").strip() or "contacts_export.csv"
    with open(fname, "w", newline='', encoding="utf-8") as csvfile:
        fieldnames = ["id", "name", "phone", "email", "address", "notes"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for c in contacts:
            writer.writerow({k: c.get(k, "") for k in fieldnames})
    print(f"Exported {len(contacts)} contacts to {fname}.")


def main_menu():
    contacts = load_contacts()
    actions = {
        "1": ("Add contact", add_contact),
        "2": ("List contacts", list_contacts),
        "3": ("View contact", view_contact),
        "4": ("Edit contact", edit_contact),
        "5": ("Delete contact", delete_contact),
        "6": ("Search contacts", search_contacts),
        "7": ("Export to CSV", export_csv),
        "0": ("Exit", None),
    }

    while True:
        print("\n=== Contact Book ===")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if not action:
            print("Invalid option.")
            continue
        _, func = action
        func(contacts)


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nExiting. Goodbye!")
