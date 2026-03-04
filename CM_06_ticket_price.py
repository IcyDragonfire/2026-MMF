# Functions
def int_check(question):
    """Checks user enters an integer """

    error = "Enter an integer"

    while True:

        try:

            response = int(input(question))

            return response

        except ValueError:
            print(error)

def not_blank(question):
    """Checks that the users response isn't blank"""

    while True:
        response = input(question)

        if response != "":
            return response

        print("You can not make this answer blank. Try again. \n")

def string_check(question, valid_answers=('yes', 'no'),
                 num_letters=1):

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


# Main Routine

# Initialise variables
payment_ans = ('cash', 'credit')

# Ticket price constants
CHILD_PRICE = 7.50
ADULT_PRICE = 10.50
SENIOR_PRICE = 6.50

# credit card surcharge (5%)
CREDIT_SURCHARGE = 0.05

# loop for testing purposes
while True:
    print()

    # ask user for name
    name = not_blank("Name: ")

    # Ask user for age
    age = int_check("Age: ")

    # output error / success message
    if age < 12:
        print(f"{name} is too young")
        continue

    # Child ticket price (7.50)
    elif 12 <= age < 16:
        ticket_price = CHILD_PRICE

    # Adult ticket price (10.50)
    elif 16 <= age < 65:
        ticket_price = ADULT_PRICE

    # Senior ticket price (6.50)
    elif 65 <= age < 121:
        ticket_price = SENIOR_PRICE

    else:
        print(f"{name} is too old")
        continue

    # ask user for payment method
    pay_method = string_check("Payment method: ", payment_ans, 2 )

    if pay_method == "cash":
        surcharge = 0

    # if Credit, add surcharge
    else:
        surcharge = ticket_price * CREDIT_SURCHARGE

    # calculate total payable
    total_to_pay = ticket_price + surcharge

    print(f"{name}'s ticket cost ${ticket_price:.2f}, they paid by {pay_method} "
          f"so the surcharge is ${surcharge:.2f}\n"
          f"The total payable is ${total_to_pay:.2f}\n")
