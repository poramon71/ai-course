print(" - Find a TIME")
NM = float(input("Your distance in NM:"))
knots = int(input("Your speed in knots:"))
Time = float (NM / knots) * 60
TimeH = int(Time // 60)
TimeM = int(Time % 60)
print(f"Total time: {TimeH:} hours, {TimeM:.0f} minutes")
