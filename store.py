products = {
    1: {"name": "تلفون Samsung A15", "price": 180000},
    2: {"name": "سماعة Bluetooth", "price": 25000},
    3: {"name": "باور بانك 20000", "price": 35000},
    4: {"name": "شاحن سريع 25W", "price": 15000},
    5: {"name": "جراب جلد", "price": 8000}
}

cart = []

print("=== Sudan-Store ===")
for num, item in products.items():
    print(f"{num}. {item['name']} - {item['price']} جنيه")
print("0. انهاء الطلب")

while True:
    try:
        choice = int(input("\nاختار رقم المنتج: "))
    except ValueError:
        print("ادخل رقم صحيح")
        continue

    if choice == 0:
        break
    if choice in products:
        try:
            quantity = int(input("الكمية: "))
        except ValueError:
            print("ادخل كمية برقم")
            continue
        cart.append({"item": products[choice], "qty": quantity})
    else:
        print("رقم غير صحيح")

if cart:
    total = 0
    print("\n========= الفاتورة ==========")
    for index, i in enumerate(cart, 1):
        subtotal = i["item"]["price"] * i["qty"]
        total += subtotal
        print(f"{index}_ {i['qty']} x {i['item']['name']} = {subtotal}")

    print(f"\nالمجموع النهائي: {total} جنيه")
    print("=============================")

    print("\nطريقة الدفع:")
    print("1. كاش عند الاستلام")
    print("2. بنك")
    try:
        pay_method = int(input("اختار 1 او 2: "))
    except ValueError:
        pay_method = 0
    pay_text = "كاش عند الاستلام" if pay_method == 1 else "بنكك - 1234567" if pay_method == 2 else "غير محدد"
    print(f"الدفع: {pay_text}")
else:
    print("السلة فاضية")
