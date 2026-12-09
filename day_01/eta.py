print(" - Find a TIME")
distance_nm = float(input("Your distance in NM:"))
knots = int(input("Your speed in knots:"))
time = float (distance_nm / knots) * 60
time_hour = int(time // 60)
time_minute = int(time % 60)
print(f"Total time: {time_hour:} hours, {time_minute:.0f} minutes")
