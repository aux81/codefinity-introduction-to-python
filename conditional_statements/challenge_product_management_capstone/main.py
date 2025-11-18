# Input variables
days_until_expiration = 5  # Example value
stock_level = 60           # Example value
product_type = "Perishable"  # Can be "Perishable" or "Non-Perishable"

if product_type == "Perishable":
    # 30% if expiring in 3 days or less and stock over 50
    if days_until_expiration <= 3 and stock_level > 50:
        print("30% discount applied")
    # 20% if expiring in 4–6 days and stock over 50
    elif 4 <= days_until_expiration <= 6 and stock_level > 50:
        print("20% discount applied")
    # 10% if expiring in 7+ days OR stock 50 or less
    elif days_until_expiration > 6 or stock_level <= 50:
        print("10% discount applied")
else:
    print("No discount available for non-perishable items.")