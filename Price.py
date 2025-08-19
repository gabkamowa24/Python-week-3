# Define a function named calculate_discount
# This function takes in two arguments:
#   price -> the original price of the item
#   discount_percent -> the discount percentage to be applied
def calculate_discount(price, discount_percent):
    # Check if the discount percentage is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = (discount_percent / 100) * price
        # Subtract discount from original price to get the final price
        final_price = price - discount_amount
        return final_price
    else:
        # If discount is less than 20%, return the original price
        return price


# ------------------------- MAIN PROGRAM -------------------------

# Prompt the user to enter the original price
# float() is used to allow decimal numbers as input
price = float(input("Enter the original price of the item: "))

# Prompt the user to enter the discount percentage
discount_percent = float(input("Enter the discount percentage: "))

# Call the function to calculate the final price
final_price = calculate_discount(price, discount_percent)

# Print the final price
# If discount was applied, final_price will be less than price
# If not applied, final_price will be the same as price
print("The final price after applying discount (if applicable) is:", final_price)
