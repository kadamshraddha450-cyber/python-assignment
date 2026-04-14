# Question 2: Restaurant Bill Calculator
# Write a Python program that calculates the total restaurant bill including
# service charge, tax, and tip.

def calculate_restaurant_bill(meal_cost):
    service_charge = meal_cost * 0.1  # 10% service charge
    amount_after_service = meal_cost + service_charge
    tax = amount_after_service * 0.05  # 5% tax
    tip = amount_after_service * 0.05  # 5% tip
    total_bill = amount_after_service + tax + tip
    print(f"Meal Cost: {meal_cost}")
    print(f"Service Charge (10%): {service_charge}")
    print(f"Tax (5%): {tax}")
    print(f"Tip (5%): {tip}")
    print(f"Total Bill: {total_bill}")
    return total_bill


# Test the restaurant bill calculator
meal_cost = float(input("Enter the meal cost: "))
calculate_restaurant_bill(meal_cost)
