# 1. Create a list of your friends' names. The list should have at least 5 names.
#    Create a list of tuples. Each tuple should contain a friend's name and the length of the name. 
#    For example, if someone’s name is Aditya, the tuple would be: ('Aditya', 6)


# List of friends
friends = ["Aditya", "Neha", "Rohit", "Sanya", "Vikram"]

# Create list of tuples with name and its length
name_lengths = [(friend, len(friend)) for friend in friends]

print(name_lengths)




# 2.You and your partner are planning a trip, and you want to track expenses.
#   Create two dictionaries, one for your expenses and one for your partner's
#   expenses. Each dictionary should contain at least 5 expense categories and their
#   corresponding amounts.
#   For example: 
#   Your expenses 
#   your_expenses = { 
#   "Hotel": 1200, 
#   "Food": 800, 
#   "Transportation": 500, 
#   "Attractions": 300, 
#   "Miscellaneous": 200 
#   } 
#   Your partner's expenses 
#   partner_expenses = { 
#   "Hotel": 1000, 
#   "Food": 900, 
#   "Transportation": 600, 
#   "Attractions": 400, 
#   "Miscellaneous": 150 
#   }
#   Calculate the total expenses for each of you and print the results. 
#   Determine who spent more money overall and print the result. 
#   Find out the expense category where there is a significant difference in spending
#   between you and your partner. 
#   Print the category and the difference.


# Your expenses
your_expenses = {
    "Hotel": 1200,
    "Food": 800,
    "Transportation": 500,
    "Attractions": 300,
    "Miscellaneous": 200
}

# Partner's expenses
partner_expenses = {
    "Hotel": 1000,
    "Food": 900,
    "Transportation": 600,
    "Attractions": 400,
    "Miscellaneous": 150
}

# Total expenses
total_your = sum(your_expenses.values())
total_partner = sum(partner_expenses.values())

print("Your total expenses:", total_your)
print("Partner's total expenses:", total_partner)

# Who spent more
if total_your > total_partner:
    print("You spent more money overall.")
elif total_partner > total_your:
    print("Your partner spent more money overall.")
else:
    print("Both spent the same amount.")

# Find category with significant difference
max_diff = 0
diff_category = ""
for category in your_expenses:
    diff = abs(your_expenses[category] - partner_expenses[category])
    if diff > max_diff:
        max_diff = diff
        diff_category = category

print("Category with highest spending difference:", diff_category)
print("Difference:", max_diff)


