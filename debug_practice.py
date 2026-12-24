prices = [120, 45, 300, 80]
total = 0

for price in prices:
    if price > 100:
        discount = price * 0.1
        price = price - discount
    total = total + price

print(f"Итого: {total}")