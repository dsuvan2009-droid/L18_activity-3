def hotel_cost(total_nights):
    return total_nights * 3450

def plane_ride_cost(city):
    if city == "London":
        return 8000
    elif city == "Ho Chi Minh City":
        return 900
    elif city == "Bangalore":
        return 1800
    else:
        return "Sorry, we don't have data for that city."
    
def rental_car_cost(days):
    if days >= 7:
        return days * 2000
    elif days >= 3:
        return days * 1200
    else:
        return days * 900

def trip_cost(city, days, extra_costs):
    return plane_ride_cost(city) + hotel_cost(days) + rental_car_cost(days) + extra_costs
print("The cost of car rentals:", rental_car_cost(5))
print("The cost of hotel stays:", hotel_cost(5))
print("The cost of plane rides:", plane_ride_cost("London"))
print("The total cost of the trip:", trip_cost("London", 5, 1000))


