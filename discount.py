def calculate_discount(price, discount):
    if discount < 21:
        new_price = price
    else:
        new_price = price * (1 - discount / 100)
    return new_price


# Example usage
price = input("Enter the price: ")
discount = input("Enter the discount percentage: ")

print(calculate_discount(float(price), float(discount)))
