from datetime import datetime

# -----------------------
# FIXED BRIDGE DATA
# -----------------------
BRIDGE_OPEN_DATE = datetime(2024, 12, 19)

cars_per_day = 30000
bridge_miles = 0.84
detour_miles = 8.38
speed_mph = 45
avg_mpg = 25
co2_per_gallon = 8887  # grams CO2 per gallon (EPA)

# -----------------------
# USER INPUT
# -----------------------
current_date_input = input("Enter current date (MM.DD.YYYY): ")
current_date = datetime.strptime(current_date_input, "%m.%d.%Y")

# -----------------------
# CALCULATIONS
# -----------------------
days = (current_date - BRIDGE_OPEN_DATE).days

# Distance
miles_saved_per_car = detour_miles - bridge_miles
miles_saved_per_day = miles_saved_per_car * cars_per_day
miles_saved_year = miles_saved_per_day * 365
miles_saved_total = miles_saved_per_day * days

# Time
detour_time = detour_miles / speed_mph
bridge_time = bridge_miles / speed_mph
minutes_saved_per_car = (detour_time - bridge_time) * 60

hours_saved_day = (minutes_saved_per_car * cars_per_day) / 60
hours_saved_year = hours_saved_day * 365
hours_saved_total = hours_saved_day * days

years_saved_year = hours_saved_year / 8760
years_saved_total = hours_saved_total / 8760

# Fuel
gallons_saved_year = miles_saved_year / avg_mpg
gallons_saved_total = miles_saved_total / avg_mpg

# CO2
co2_year_metric = (gallons_saved_year * co2_per_gallon) / 1_000_000
co2_total_metric = (gallons_saved_total * co2_per_gallon) / 1_000_000

# -----------------------
# OUTPUT
# -----------------------
print("\n===== BRIDGE SAVINGS REPORT =====")
print("Days since opening:", days)

print("\n--- Distance Saved ---")
print("Miles saved per day:", round(miles_saved_per_day,2))
print("Miles saved per year:", round(miles_saved_year,2))
print("Total miles saved:", round(miles_saved_total,2))

print("\n--- Time Saved ---")
print("Minutes saved per car:", round(minutes_saved_per_car,2))
print("Hours saved per year:", round(hours_saved_year,2))
print("Total hours saved:", round(hours_saved_total,2))
print("Years saved per year:", round(years_saved_year,2))
print("Total years saved:", round(years_saved_total,2))

print("\n--- Fuel + CO2 ---")
print("Fuel saved per year (gal):", round(gallons_saved_year,2))
print("Total fuel saved (gal):", round(gallons_saved_total,2))
print("CO2 saved per year (metric tons):", round(co2_year_metric,2))
print("Total CO2 saved (metric tons):", round(co2_total_metric,2))