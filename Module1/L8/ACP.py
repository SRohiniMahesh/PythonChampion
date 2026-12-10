# GROCERY COST COMPARISON TOOL
print("=== GROCERY COST COMPARISON TOOL ===")

# ---------- PART 1: what did this week's shop cost per person? ----------
rice_price = 12            # (given)
milk_price = 4             # (given)
fruit_price = 8            # (given)
number_of_baskets = 2      # (given)
family_members = 4         # (given)
# YOUR CODE HERE
# Add the three prices first, then multiply by the baskets, then divide by the family.
# You need parentheses. Print the result.
total_price=(rice_price+milk_price+fruit_price)*2
print("total_price:",total_price)
cost_per_person = total_price/family_members      # placeholder: replace this line with your own
print("cost_persperson",cost_per_person)

# ---------- PART 2: can the items be shared equally? ----------
# YOUR CODE HERE
# Ask for total_items and people. Wrap both in int().
total_items=int(input("enter the total items"))
people=int(input("enter no. of people"))
# Use % to check: remainder 0 -> they divide equally.
remainder=total_items%people
if remainder==0:
    print(f"{total_items}divide equally among {people}")
# Otherwise say they do not, and show how many are left over.
else:
    print("they do not divide equally and leftover is",remainder)

# ---------- PART 3: compare with three stores ----------
weekly_average = 72.5      # (given) the corrected weekly average
store_a_average = 70       # (given)
store_b_average = 75       # (given)
store_c_average = 80       # (given)
# YOUR CODE HERE
# Use and with if / elif / else to fill verdict:
#   below all three  -> "cheaper than all three stores"
#   above all three  -> "more expensive than all three stores"
#   otherwise        -> "somewhere in between the three stores"
if weekly_average > store_a_average and weekly_average > store_a_average and weekly_average > store_a_average:
   verdict="more expensive than all three stores"
elif weekly_average < store_a_average and weekly_average < store_a_average and weekly_average < store_a_average:
   verdict="cheaper than all three stores"
else:
    verdict = "somewhere in between the three stores"              # placeholder: replace this line with your own

print("\n=== SUMMARY ===")                                   # (given)
print("Cost per person this week:", cost_per_person)         # (given)
print("Weekly average           :", weekly_average)          # (given)
print("Verdict                  :", verdict)                 # (given)