# SmartFit membership and workout recommendation assistant

try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Invalid age. Please enter a whole number.")
    raise SystemExit

if age < 0:
    print("Invalid age. Age cannot be negative.")
    raise SystemExit

# Recommend a fitness program based on age
if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif age <= 40:
    print("You are eligible for the Regular Fitness Program.")
else:
    print("You are eligible for the Senior Wellness Program.")

# Ask about medical conditions
medical_response = input(
    "Do you have any medical conditions? (yes/no): "
).strip().lower()

if medical_response not in ("yes", "no"):
    print("Invalid input. Please enter 'yes' or 'no'.")
    raise SystemExit

has_condition = medical_response == "yes"

# Check whether medical clearance is required
if age >= 40 and has_condition:
    print("Medical clearance required before joining.")
elif age < 40 or not has_condition:
    print("You can proceed with registration.")

# Choose a membership plan
membership = input("Choose a membership type (Basic/Premium): ")
membership = membership.strip().lower()

if membership == "basic":
    training_response = input(
        "Would you like personal training? (yes/no): "
    ).strip().lower()

    if training_response == "yes":
        monthly_fee = 45
        wants_training = True
        print("Basic plan with personal training: $45 per month.")
    elif training_response == "no":
        monthly_fee = 30
        wants_training = False
        print("Basic plan: $30 per month.")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
        raise SystemExit

    if not wants_training:
        print("Consider upgrading to Premium for more benefits!")

elif membership == "premium":
    monthly_fee = 60
    wants_training = False
    print("Premium plan: $60 per month.")

    if age < 30:
        monthly_fee = monthly_fee * 0.90
        print("You qualify for a youth discount! 10% off your plan.")
        print(f"Your discounted monthly fee is ${monthly_fee:.2f}.")

    if has_condition:
        print("We recommend a free consultation before starting.")

else:
    print("Invalid membership. Please choose Basic or Premium.")
