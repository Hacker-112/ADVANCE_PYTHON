import argparse
import json
import os
import sys
from typing import Dict, Any

DATA_FILE = "library_data.json"


def init_data(path: str = DATA_FILE) -> Dict[str, Any]:
	if not os.path.exists(path):
		data = {"books": [], "patrons": [], "next_book_id": 1, "next_patron_id": 1}
		save_data(data, path)
		return data
	with open(path, "r", encoding="utf-8") as f:
		return json.load(f)


def save_data(data: Dict[str, Any], path: str = DATA_FILE) -> None:
	with open(path, "w", encoding="utf-8") as f:
		json.dump(data, f, indent=2)


def add_book(title: str, author: str, copies: int = 1, path: str = DATA_FILE) -> None:
	data = init_data(path)
	book_id = data["next_book_id"]
	book = {"id": book_id, "title": title, "author": author, "copies": copies, "available": copies}
	data["books"].append(book)
	data["next_book_id"] += 1
	save_data(data, path)
	print(f"Added book {book_id}: {title} by {author} ({copies} copies)")


def list_books(path: str = DATA_FILE) -> None:
	data = init_data(path)
	if not data["books"]:
		print("No books in library.")
		return
	for b in data["books"]:
		print(f"[{b['id']}] {b['title']} — {b['author']} (available {b['available']}/{b['copies']})")


def find_book(data: Dict[str, Any], book_id: int):
	for b in data["books"]:
		if b["id"] == book_id:
			return b
	return None


def add_patron(name: str, path: str = DATA_FILE) -> None:
	data = init_data(path)
	pid = data["next_patron_id"]
	patron = {"id": pid, "name": name, "borrowed": []}
	data["patrons"].append(patron)
	data["next_patron_id"] += 1
	save_data(data, path)
	print(f"Added patron {pid}: {name}")


def list_patrons(path: str = DATA_FILE) -> None:
	data = init_data(path)
	if not data["patrons"]:
		print("No patrons registered.")
		return
	for p in data["patrons"]:
		print(f"[{p['id']}] {p['name']} — borrowed: {p['borrowed']}")


def find_patron(data: Dict[str, Any], patron_id: int):
	for p in data["patrons"]:
		if p["id"] == patron_id:
			return p
	return None


def borrow_book(patron_id: int, book_id: int, path: str = DATA_FILE) -> None:
	data = init_data(path)
	patron = find_patron(data, patron_id)
	if patron is None:
		print(f"Patron {patron_id} not found.")
		return
	book = find_book(data, book_id)
	if book is None:
		print(f"Book {book_id} not found.")
		return
	if book["available"] <= 0:
		print(f"No available copies of '{book['title']}'.")
		return
	patron["borrowed"].append(book_id)
	book["available"] -= 1
	save_data(data, path)
	print(f"Patron {patron_id} borrowed book {book_id}.")
def return_book(patron_id: int, book_id: int, path: str = DATA_FILE) -> None:
	data = init_data(path)
	patron = find_patron(data, patron_id)
	if patron is None:
		print(f"Patron {patron_id} not found.")
		return
	book = find_book(data, book_id)
	if book is None:
		print(f"Book {book_id} not found.")
		return
	if book_id not in patron["borrowed"]:
		print(f"Patron {patron_id} does not have book {book_id} borrowed.")
		return
	patron["borrowed"].remove(book_id)
	book["available"] += 1
	save_data(data, path)
	print(f"Patron {patron_id} returned book {book_id}.")


def status(path: str = DATA_FILE) -> None:
	data = init_data(path)
	print("Books:")
	list_books(path)
	print("\nPatrons:")
	list_patrons(path)


def build_parser() -> argparse.ArgumentParser:
	p = argparse.ArgumentParser(description="Simple library management CLI")
	sub = p.add_subparsers(dest="cmd")

	a = sub.add_parser("add-book", help="Add a new book")
	a.add_argument("--title", required=True)
	a.add_argument("--author", required=True)
	a.add_argument("--copies", type=int, default=1)

	sub.add_parser("list-books", help="List all books")

	ap = sub.add_parser("add-patron", help="Register a new patron")
	ap.add_argument("--name", required=True)

	sub.add_parser("list-patrons", help="List patrons")

	b = sub.add_parser("borrow", help="Borrow a book")
	b.add_argument("--patron-id", type=int, required=True)
	b.add_argument("--book-id", type=int, required=True)

	r = sub.add_parser("return", help="Return a book")
	r.add_argument("--patron-id", type=int, required=True)
	r.add_argument("--book-id", type=int, required=True)

	sub.add_parser("status", help="Show full status")

	return p


def main(argv=None):
	if argv is None:
		argv = sys.argv[1:]
	parser = build_parser()
	args = parser.parse_args(argv)

	if args.cmd == "add-book":
		add_book(args.title, args.author, args.copies)
	elif args.cmd == "list-books":
		list_books()
	elif args.cmd == "add-patron":
		add_patron(args.name)
	elif args.cmd == "list-patrons":
		list_patrons()
	elif args.cmd == "borrow":
		borrow_book(args.patron_id, args.book_id)
	elif args.cmd == "return":
		return_book(args.patron_id, args.book_id)
	elif args.cmd == "status":
		status()
	else:
		parser.print_help()


if __name__ == "__main__":
	main()
