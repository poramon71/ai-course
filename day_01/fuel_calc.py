# Калькулятор топлива на рейс
print ("--- Расчет топлива ---")

flight_time_h = float(input("Время полета, ч: "))
burn_kg_per_h = float(input("Расход, кг/ч: "))

trip_fuel = flight_time_h * burn_kg_per_h
contingency = trip_fuel * 0.05
reserve = burn_kg_per_h * 0.5 # 30 minutes
total = trip_fuel + contingency + reserve

print(f"Рейсовое топливо: {trip_fuel:.0f} kg")
print(f"Запас 5%: {contingency:.0f} kg")
print(f"Резерв 30 мин: {reserve:.0f} kg")
print(f"ИТОГО: {total:.0f} kg")
