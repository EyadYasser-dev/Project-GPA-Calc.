#Question 1
"""#part A
num = int(input("Enter a list range: "))
N = []
for i in range(num):
    number = int(input("Enter a number: "))
    N.append(number)
print(N) 
N.insert(0,0)
print(N)
N.extend ([10,20])
print(N)
N.remove(0)
print(N)
x = N.pop()
print("Popped item:", x)
#part B
print ("The Updated List:", N)
print ("The Length:", len(N))
print ("The Maximum:", max(N))
print ('The Minimum:', min(N))
avg = sum(N) / len(N)
print(f"Average: {avg:.2f}" )
print ("Even Number:", N[::2])
print ("Reversed Items:", N[::-1])
#part C
greater_than_10 = [i for i in N if i > 10]
print("Numbers greater than 10:", greater_than_10)
odd_squares = [i**2 for i in N if i % 2 != 0]
print("Squares of odd numbers:", odd_squares)"""
#==============================================================
#Question 2
"""catalog = ["mouse", "keyboard", "monitor", "cable", "keyboard"]
print("Count of 'keyboard':", catalog.count("keyboard"))
print("Index of 'monitor':", catalog.index("monitor"))
catalog.remove("keyboard")
catalog.append("webcam")
catalog.insert(2, "headset")
catalog.sort()
print("Sorted: ", catalog)
catalog.reverse()
print("Reversed: ", catalog)
Backup = catalog.copy()
catalog.clear()
print ("Catalog:", catalog)
print("Backup:", Backup)"""
#==============================================================
#Question 3
#part A
"""students = {"Ahmed": 88 , "Sara":94, "Omar":72, "Mona":65}
print("Youssef lookup:", students.get("Youssef", "Not Found"))
setdefault = students.setdefault("Youssef", 80)
update = students.update({"Omar": 79})
remove = students.pop("Mona")
print("Removed Mona:", remove)
#part B
print("Count",students.__len__())
list_of_students = list(students.keys())
print("Names:",list_of_students)
print("Marks:", list(students.values()))
#part C
for name, mark in students.items():
    print(f"{name}: {mark}")
avg = sum(students.values()) / len(students)
print(f"Class Average: {avg:.2f}")
top_student = max(students, key=students.get)
print(f"Top Student: {top_student}", students[top_student])"""
#==============================================================
#Question 5
#Part A
"""inventory = {
    "laptop": {"price": 15000, "stock": 4},
    "mouse": {"price": 250, "stock": 12},
    "keyboard": {"price": 600, "stock": 0},
    "monitor": {"price": 4500, "stock": 3}
}

purchased_items = []
total_cost = 0
while True:
    item = input("Enter item (or 'done'):").strip().lower()

    if item == "done":
        break

    if item not in inventory:
        print("Item not found.")
        continue

    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity.")
        continue

    if qty <= 0:
        print("Invalid quantity.")
        continue

    available = inventory[item]["stock"]
    if qty > available:
        print(f"Insufficient stock! Available: {available}")
        continue

    inventory[item]["stock"] -= qty
    cost = inventory[item]["price"] * qty
    total_cost += cost

    if item not in purchased_items:
        purchased_items.append(item)

    print(f"Added: {qty} x {item} = {cost} EGP")
#part B
print("Total bill:", total_cost, "EGP")
print("Purchased items:", purchased_items)
print("Out of stock: ", [i for i in inventory if inventory [i]['stock'] == 0])
print("Updated Inventory:")
for name, info in inventory.items():
    print(f"{name}: {"Price -> " + str(info['price'])} EGP | {info['stock']} in stock")
"""