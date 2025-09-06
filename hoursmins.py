minutes = int(input("Enter number of minutes: "))

hours = minutes // 60
remaining = minutes % 60

print(str(minutes) + " minutes is " + str(hours) + " hour(s) and " + str(remaining) + " minute(s).")