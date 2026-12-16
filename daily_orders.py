# Global value: the total recorded outside the function
cups_sold = 200


def update_sales():
    # This local name shadows the global name inside this function.
    cups_sold = 250
    print("Local cups_sold:", cups_sold)
    print("Global cups_sold:", globals()["cups_sold"])


update_sales()
print("Global cups_sold after function:", cups_sold)

# The five values represent Monday through Friday in this example.
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
daily_orders = [120, 150, 180, 90, 200]
price_per_cup = 5

# map() applies the lambda function to each daily cup count.
daily_revenues = list(map(lambda cups: cups * price_per_cup, daily_orders))

# max() finds the greatest number of cups sold; index links it to a day.
highest_daily_sales = max(daily_orders)
busiest_day = days[daily_orders.index(highest_daily_sales)]

print("Daily revenues ($):", daily_revenues)
print("Highest daily sales:", highest_daily_sales, "cups")
print("Busiest day:", busiest_day)
