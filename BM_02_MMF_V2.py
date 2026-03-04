import pandas

from CM_08_ticket_price_panda import mini_movie_dict


# Functions
def make_statement(statement, decoration):
    pass


def string_check(question, valid_answers=('yes', 'no'), num_letters=1):
    while True:

        response = input(question).lower()

        for item in valid_answers:

            # check if the response is the entire word
            if response == item:
                return item

            # check if it's in the 'n' letters
            elif response == item[:num_letters]:
                return item

        print(f"Choose an item from {valid_answers}\n")


def instructions():
    make_statement("Instructions", "🛃")

    print('''

For each ticket holder enter ...
- Their name
- Their age
- The payment method (cash / credit)

The program will record the ticket sale and calculate the 
ticket cost (and the profit).

Once you have either sold all of the tickets or entered the 
exit code ('xxx'), the program will display the ticket
sales information and write the data to a text file.

It will also choose one lucky ticker holder who wins the draw (their ticket is free).

''')


def not_blank(question):
    """Checks that the users response isn't blank"""

    while True:
        response = input(question)

        if response != "":
            return response

        print("You can not make this answer blank. Try again. \n")


def int_check(question):
    """Checks user enters an integer """

    error = "Enter an integer"

    while True:

        try:

            response = int(input(question))

            return response

        except ValueError:
            print(error)

# currency formatting function
def currency(x):
    return "${:.2f}".format(x)

# Main Routine

# Initialise ticket numbers
MAX_TICKETS = 5
tickets_sold = 0

# Initialise variables
payment_ans = ('cash', 'credit')

# ticket price list
CHILD_PRICE = 7.50
ADULT_PRICE = 10.50
SENIOR_PRICE = 6.50

# credit surcharge (5%)
CREDIT_SURCHARGE = 0.05

# lists to hold ticket details
all_names = []
all_ticket_costs = []
all_surcharges = []

mini_movie_dict = {
    'Name': all_names,
    'Ticket Price': all_ticket_costs,
    'Surcharge': all_surcharges
}

# program main heading
make_statement("Mini-Movie Fundraiser Program", "🍿")

# ask user if they want to see the instructions
# display them if necessary
print()
want_instructions = string_check("Do you want Instructions? ")

if want_instructions == "yes":
    instructions()

print()

# loop to get name, and payment details
while tickets_sold < MAX_TICKETS:
    # ask user for name
    print()
    name = not_blank("Name: ")
    # If name is exit code, break out of the loop
    if name == "xxx":
        break

    # Ask user for age
    age = int_check("Age: ")

    # Output error message / success message
    if age < 12:
        print(f"{name} is too young")
        continue

    # child ticket price is $7.50
    elif age < 16:
        ticket_price = CHILD_PRICE

    # adult ticket price is $10.50
    elif age < 65:
        ticket_price = ADULT_PRICE

    # senior ticket price is $6.50
    elif age < 121:
        ticket_price = SENIOR_PRICE

    else:
        print(f"{name} is too old")
        continue

    # ask user for payment method
    pay_method = string_check("Payment method: ", payment_ans, 2)

    if pay_method == "cash":
        surcharge = 0

    # if paying by credit, calculate surcharge cost
    else:
        surcharge = ticket_price * CREDIT_SURCHARGE

    # calculate total payable...
    total_to_pay = ticket_price + surcharge

    # add name, ticket cost and surcharge
    all_names.append(name)
    all_ticket_costs.append(ticket_price)
    all_surcharges.append(surcharge)

    tickets_sold += 1

# end of ticket loop
# Create Dataframe / Table from dictionary
mini_movie_frame = pandas.DataFrame(mini_movie_dict)

# Calculate the total payable for each ticket
mini_movie_frame['Total'] = mini_movie_frame['Ticket Price'] + mini_movie_frame['Surcharge']
mini_movie_frame['Profit'] = mini_movie_frame['Ticket Price'] - 5

# Work out total paid and profit
total_paid = mini_movie_frame['Total'].sum()
total_profit = mini_movie_frame['Profit'].sum()

# Currency formatting (uses currency function)
add_dollars = ['Ticket Price', 'Surcharge', 'Total', 'Profit']
for var_item in add_dollars:
    mini_movie_frame[var_item] = mini_movie_frame[var_item].apply(currency)

#Output movie frame without index
print(mini_movie_frame.to_string(index=False))


print(mini_movie_frame)
print()
print(f"Total Paid: ${total_paid:.2f}")
print(f"Total Profit: ${total_profit:.2f}")


if tickets_sold == MAX_TICKETS:
    print(f"We have sold all {MAX_TICKETS} tickets")
else:
    print(f"We have sold {tickets_sold} out of {MAX_TICKETS} tickets")
