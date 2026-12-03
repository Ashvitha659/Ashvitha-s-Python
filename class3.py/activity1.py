field1 = 120
field2 = 150
field3 = 85
field4 = 95
field5 = 110

total = field1 + field2 + field3 + field4 + field5
average = total / 5

print("Total harvest: :", total, "kg")
print("Average harvest per field: :", average, "kg")

price_per_kg = 15
earnings = total * price_per_kg
print("Total earnings: : Rs.", earnings)

bags = total // 25
leftover = total % 25

print("Full bags packed: ", bags)
print("Leftover harvest: ", leftover, "kg")

last_year = 500
print("better than last year:", total > last_year)
print("worse than last year:", total < last_year)
print("same as last year:", total == last_year)

total+= 30
print("Total harvest adding bonus Field: ", total, "kg")

total-= 15
print("Total seed reserve: ", total, "kg")

bags = total // 25
print("Final Bags packed    : ", bags)