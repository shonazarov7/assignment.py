stock = {"tomato": 10, "cucumber": 8, "melon": 12, "eggplant": 6}
def read_amount(text):
    text=text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount=int(text)
    if amount<1 or amount>15:
        raise ValueError("amount must be from 1 to 15")
    return amount
def sell(stock, plant, amount):
    available=stock[plant]
    if amount>available:
        raise ValueError(f"only {available} left")
    stock[plant]=available-amount
def handle_line(stock,line):
    if line.count(":")!=1:
        raise ValueError("use the format 'plant : amount'")
    plant_part, amount_part = line.split(":")
    plant = plant_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, plant, amount)
    return (plant, amount)
sold={}
accepted=0
rejectd=0
while True:
    sale=input("Enter a sale: ")
    if sale.strip().lower()=="done":
        break
    try:
        plant, amount = handle_line(stock, sale)
    except ValueError as error:
        rejectd+=1
        print(f"{sale}-> {error}")
    except KeyError as error:
        rejectd+=1
        print(f"{sale}-> unknown plant {error}")
    else:
        sold[plant]=sold.get(plant,0)+amount
        accepted+=1
        print(f"{sale}-> sold")
print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejectd}")
if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for plant, count in sold.items():
        print(f" {plant}: {count}")
    best_plant=None
    best_count=-1
    for plant, count in sold.items():
        if count > best_count:
            best_count = count
            best_plant = plant
    print(f"Best seller: {best_plant} ({best_count} seedlings)")
out_of_stock=[plant for plant, count in stock.items() if count==0]
if out_of_stock:
    print(f"Out of stock: {','.join(out_of_stock)}")
else:
    print("Out of stock: none")
