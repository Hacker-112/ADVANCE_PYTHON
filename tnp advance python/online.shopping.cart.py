import argparse
import sys
from typing import List, Dict

class Product:
    def __init__(self, pid: int, name: str, price: float):
        self.id = pid
        self.name = name
        self.price = price

    def __repr__(self):
        return f"[{self.id}] {self.name} - ${self.price:.2f}"


class Cart:
    def __init__(self):
        self.items: Dict[int, int] = {}  # product_id -> quantity

    def add(self, pid: int, qty: int = 1):
        self.items[pid] = self.items.get(pid, 0) + qty

    def remove(self, pid: int, qty: int = 1):
        if pid in self.items:
            self.items[pid] -= qty
            if self.items[pid] <= 0:
                del self.items[pid]

    def clear(self):
        self.items.clear()

    def is_empty(self):
        return not self.items

    def total(self, products: Dict[int, Product]):
        return sum(products[pid].price * qty for pid, qty in self.items.items() if pid in products)

    def __repr__(self):
        return f"Cart({self.items})"


def get_sample_products() -> Dict[int, Product]:
    # In a real app, this would be a DB or file
    plist = [
        Product(1, "Laptop", 999.99),
        Product(2, "Phone", 499.99),
        Product(3, "Headphones", 79.99),
        Product(4, "Book", 12.49),
        Product(5, "Coffee Mug", 7.99),
    ]
    return {p.id: p for p in plist}


def list_products(products: Dict[int, Product]):
    print("Available products:")
    for p in products.values():
        print(f"  {p}")


def show_cart(cart: Cart, products: Dict[int, Product]):
    if cart.is_empty():
        print("Your cart is empty.")
        return
    print("Your cart:")
    for pid, qty in cart.items.items():
        if pid in products:
            p = products[pid]
            print(f"  {p.name} x{qty} = ${p.price * qty:.2f}")
    print(f"Total: ${cart.total(products):.2f}")


def checkout(cart: Cart, products: Dict[int, Product]):
    if cart.is_empty():
        print("Cart is empty. Nothing to checkout.")
        return
    print("Checking out...")
    show_cart(cart, products)
    print("Thank you for your purchase!")
    cart.clear()


def build_parser():
    p = argparse.ArgumentParser(description="Online Shopping Cart CLI")
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("list", help="List all products")

    a = sub.add_parser("add", help="Add product to cart")
    a.add_argument("--id", type=int, required=True, help="Product ID")
    a.add_argument("--qty", type=int, default=1, help="Quantity")

    r = sub.add_parser("remove", help="Remove product from cart")
    r.add_argument("--id", type=int, required=True, help="Product ID")
    r.add_argument("--qty", type=int, default=1, help="Quantity")

    sub.add_parser("cart", help="Show cart contents")
    sub.add_parser("clear", help="Clear the cart")
    sub.add_parser("checkout", help="Checkout and clear cart")

    return p


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)

    products = get_sample_products()
    # In-memory cart for this session
    cart = Cart()

    if args.cmd == "list":
        list_products(products)
    elif args.cmd == "add":
        if args.id not in products:
            print(f"Product ID {args.id} not found.")
        else:
            cart.add(args.id, args.qty)
            print(f"Added {args.qty} x {products[args.id].name} to cart.")
    elif args.cmd == "remove":
        if args.id not in products:
            print(f"Product ID {args.id} not found.")
        else:
            cart.remove(args.id, args.qty)
            print(f"Removed {args.qty} x {products[args.id].name} from cart.")
    elif args.cmd == "cart":
        show_cart(cart, products)
    elif args.cmd == "clear":
        cart.clear()
        print("Cart cleared.")
    elif args.cmd == "checkout":
        checkout(cart, products)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()