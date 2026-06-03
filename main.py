def add_tax(price):
    return price + 10


def apply_discount(price):
    return price - 5


def calculate_final_price(price):
    taxed_price = add_tax(price)
    final_price = apply_discount(taxed_price)
    return final_price


print(calculate_final_price(100))