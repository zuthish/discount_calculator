def calculate_discount(price,discount_percent):
    if discount_percent >= 20:
        discount = price * (discount_percent / 100)
        return price - discount
    else:
        return price

original_price = int(input('Enter original price: '))
percent = int(input('Enter the discount percent: '))

final_price = calculate_discount(original_price,percent)

if percent >= 20:
    print(f'discounted price: {final_price}')
else:
    print(f'No discount applied: {original_price}')