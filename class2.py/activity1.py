name =  input("Enter your name: ")
gadget = input("Enter your favorite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
hieght_m = 1.65
is_active = True

print("Name: ", name, "-->: type" , type(name))
print("gadget: ", gadget, "-->: type" , type(gadget))
print("Agent Number: ", agent_number, "-->: type" , type(agent_number))
print("Speed Rating: ", speed_rating, "-->: type" , type(speed_rating))
print("Mission Count: ", mission_count, "-->: type" , type(mission_count))
print("Height (m): ", hieght_m, "-->: type" , type(hieght_m))
print("Is Active: ", is_active, "-->: type" , type(is_active))

agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
mission_count_text = str(mission_count)
status_text = str(is_active)

print("Agent Number As Text", agent_number_text, "-->: type" , type(agent_number_text))
print("Speed Rating As Text", speed_rating_text, "-->: type" , type(speed_rating_text))
print("Mission Count As Text", mission_count_text, "-->: type" , type(mission_count_text))
print("Status As Text", status_text, "-->: type" , type(status_text))

first_three = name[0:3]
last_three = name[-1:]
print("First Three Characters: ", first_three)
print("Last Three Characters: ", last_three)
code_name =  first_three + last_three
print("Code Name: ", code_name)

reversed_gadget = gadget[::-1]
print("Reversed Gadget: ", reversed_gadget)

badge_line1 = "AGENT " + code_name.upper()
badge_line2 = "ID:" + agent_number_text + " | " + "MISSIONS:" + mission_count_text
badge_line3 = "SPEED RATING: " + speed_rating_text + " | " + "STATUS: " + status_text
badge_line4 = "SECRET GADGET CODE: " + reversed_gadget.upper()

print("")
print("=====SECRET AGENT BADGE=====")
print(badge_line1)
print(badge_line2)
print(badge_line3)
print(badge_line4)
print("==============================")
