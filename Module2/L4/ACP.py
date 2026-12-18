# ================================
# GROCERY BILLING QUEUE
# ================================

print("=== Grocery Billing Queue ===\n")

# ---------- PART 1: the five counters ----------
# YOUR CODE HERE
# Three counters for the price bands: low_price_items, medium_price_items,
# high_price_items — all start at 0.
low_price_items=0
medium_price_items=0
high_price_items=0
# Two more for the day: customers_served and total_sales — both start at 0.
customers_served=0
total_sales=0
# Also make a variable  billing = True  to control the outer loop.
billing=True


# ---------- PART 2: the OUTER while loop — one customer per repeat ----------
# YOUR CODE HERE
# while billing:
#     ask for the customer's name
#     ask how many items they are buying, wrapped in int()
while billing:
    customer_name=input("enter your name")
    no_items=int(input("enter the number of items"))


# ---------- PART 3: continue on a bad item count ----------
# YOUR CODE HERE
# Still inside the outer loop, before anything else happens:
# if the item count is 0 or less, print a message and use continue.
    if no_items <= 0:
       print("items counts must be more than zero")
       continue

# ---------- PART 4: the INNER while loop — one item per repeat ----------
# YOUR CODE HERE
# Set customer_total = 0 and item_number = 1 first.
    customer_total=0
    item_number=1
# Then:  while item_number <= item_count:
#            ask for item name, price, quantity
#            (price and quantity wrapped in int())
    while item_number <= no_items:
        item_name=input("enter item name")
        price=int(input("enter item price"))
        quantity=int(input("enter quantity"))


# ---------- PART 5: item total and price band ----------
# YOUR CODE HERE
# Inside the inner loop:
#   if price or quantity is 0 or less -> print a message and continue
        if price<=0 or quantity <= 0:
            print("price and quantity is null")
            continue
        item_total = price * quantity
#   print the line:    item_name: quantity x price = item_total
        print(f"{item_name}:{quantity}X{price}={item_total}")
#   add item_total to customer_total
        customer_total+=item_total
#   add quantity to the right band:  under 50 = low, 50 to 100 = medium, over 100 = high
        if price <= 50:
            low_price_items+=quantity
        elif price<=100:   
            medium_price_items+=quantity
        else:
            high_price_items+=quantity  
#   add 1 to item_number      <- forget this and the loop never ends
        item_number+=1


# ---------- PART 6: finish the customer, ask about the next ----------
# YOUR CODE HERE
# Back out in the outer loop, after the inner loop has finished:
    customers_served+=1
    total_sales+=customer_total
    print("customer's total is:",customer_total)
#   add 1 to customers_served, add customer_total to total_sales
#   print the customer's total
#   ask "Next customer? (yes/no): "
    next_customer=input("next customer?answer yes/no").strip().lower()
    if next_customer=="no":
        billing=False
#   if the answer is not yes, set billing = False


# ---------- PART 7: the NESTED for report ----------
# YOUR CODE HERE
# After the outer loop has ended:
#   an outer for loop over the three bands
#   an inner for loop printing one * per item in that band, using end=""
# Then print customers_served and total_sales.
print("\n=== Grocery Category Report ===")

for slot in range(1, 4):
    if slot == 1:
        label, total = "Low price items", low_price_items
    elif slot == 2:
        label, total = "Medium price items", medium_price_items
    else:
        label, total = "High price items", high_price_items

    if total > 0:
        print(f"  {label}: {total} ", end="")

        for item in range(total):
            print("*", end="")

        print()