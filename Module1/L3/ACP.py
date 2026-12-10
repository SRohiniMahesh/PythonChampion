# ================================
# SCHOOL CLUB MEMBER BADGE
# ================================

# ---------- PART 1: member details ----------
# YOUR CODE HERE
# Ask for the member name and the club name with input().
# Save each answer in its own variable.
name=input("Enter Your Name:")
Club=input("Enter your club name:")

# ---------- PART 2: data types ----------
# YOUR CODE HERE
# Make member_number = 8, points = 9.5 and is_active = True.
# Print each one with its data type, using type().
member_number = 8
points = 9.5
is_active = True
print("Name:", name, "-> type:", type(name))
print("ClubName:", Club, "-> type:", type(Club))
print("Member_number:", member_number, "-> type:", type(member_number))
print("Points:", points, "-> type:", type(points))
print("is_active:", is_active, "-> type:", type(is_active))

# ---------- PART 3: badge code ----------
# YOUR CODE HERE
# Join: the first 3 letters of the name,
#       the last letter of the club,
#       and the member number turned into text.
# Save it in badge_code and print it.
first3_name=name[0:3]
lastlet_club=Club[-1]
mem_number=str(member_number)
badge_code=first3_name+lastlet_club+mem_number
print(badge_code)

# ---------- PART 4: final badge ----------
print("===== CLUB BADGE =====")
# YOUR CODE HERE
# Print four lines: Member, Club, Code and Points | Active.
# Join the words and the values with +.
print("Name:"+name)
print("Club:"+Club)
print("Code:"+badge_code)
print("Points:",points,"|","is_active:",is_active)


