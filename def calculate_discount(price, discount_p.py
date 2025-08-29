def calculate_discount(price, discount_percent):
    """
    Calculate the discounted price based on the original price and discount percentage.

    :param price: Original price
    :param discount_percent: Discount percentage
    :return: Discounted price
    """
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price

# Example usage:
final_price = calculate_discount(25000, 40)
print(final_price)  # Output: 15000.0   