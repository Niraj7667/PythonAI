def make_p(size , *topp):
    """Make a pizza."""
    print(f"\nMaking a {size} pizza.")
    print("Toppings:")
    for topping in topp:
        print(f"- {topping}")