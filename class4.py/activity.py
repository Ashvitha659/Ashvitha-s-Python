temperature = int(input("Enter the temperature: "))

if temperature < 20:
    outfit = "jacket"
    print("It's cold outside,")
    print("You should wear a", outfit)
else:
    outfit = "t-shirt"
    print("It's warm outside.")
    print("You can wear a", outfit)

is_raining = input("Is it raining? (yes/no): ")
if is_raining.lower() == "yes":
    print("Don't forget your umbrella!")

wind_speed = int(input("Enter the wind speed: "))

if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It's windy outside, be careful!")
    print("You should wear a windbreaker:", outfit)
else:
    needs_windbreaker = "no"
    print("The wind speed is moderate,")
    print("You don't need a windbreaker.", outfit)

has_puddles = input("Are there puddles on the ground? (yes/no): ")
if has_puddles.lower() == "yes":
    shoes = "boots"
    print("Watch out for puddles!")
    print("You should wear boots:", shoes)
else: 
    shoes = "sneakers"
    print("No puddles around,")
    print("You can wear your sneakers:", shoes)

print("")
print("weather summary complete")

print("-----Summary of your outfit-----")
print("Temperature:", temperature, "°C")
print("Outfit:", outfit)
print("Windbreaker needed:", needs_windbreaker)
print("Shoes:", shoes)
print("-----End of summary-----")
