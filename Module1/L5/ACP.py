# ================================
# DAILY ACTIVITY PLANNER
# ================================

# ---------- PART 1: homework time ----------
# YOUR CODE HERE
# Ask for the homework time in minutes.
# Turn the answer into a whole number with int().
homework_time=int(input(" enter the minutes needed to finish homework"))

# ---------- PART 2: choose a plan ----------
# YOUR CODE HERE
# If the homework time is more than 60, set plan to "start homework now"
# and print "That is a long homework session."
# Otherwise, set plan to "finish homework quickly"
# and print "That is a short homework session."
if homework_time > 60:
    plan="start homework now"
    print("That is a long homework session")
else:
    plan="Finish homework quicly"
    print("Thats a short homework session")
# ---------- PART 3: free time ----------
# YOUR CODE HERE
# Ask: Is there free time after homework? (yes/no)
# If the answer is "yes", print a reminder to pick a hobby.
# If the answer is anything else, print nothing.
free_time=input("do you have freetime type yes/no")
if free_time=="yes":
    print("Reminder to pick a hobby")
  

# ---------- PART 4: summary ----------
print("===== DAILY PLAN =====")
# YOUR CODE HERE
# Print the homework minutes, the plan and the free time answer.
print("Homework minutes:",homework_time)
print("Plan:",plan)
print("freetime:",free_time)
