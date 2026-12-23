def calculate_fare(distance):
    if distance < 0:
        return None
    elif distance <= 5:
        return 100
    elif distance <= 10:
        return 200
    else:
        return 300


# Get distance from user

try:
    distance = float(input("Enter travelled distance in km: "))

    fare = calculate_fare(distance)

    if fare is None:
        print("Distance cannot be negative.")
    else:
        print("Total fare: RS.", fare)

except ValueError:
    print("Please enter a valid distance.")


# RIDE BOOKING SYSTEM

# Store destinations and their distances

destinations = {
    1: {"name": "Lalitpur", "distance": 4},
    2: {"name": "Bhaktapur", "distance": 8},
    3: {"name": "Pokhara", "distance": 12}
}

# Function to calculate ride fare

def calculate_fare(distance):
    fare = distance * 50
    return fare


# Ask for a rider name

rider_name = input("Enter your name: ").strip()

if not rider_name:
    print("Name cannot be empty.")

else:

    # Display available destinations

    print("\nAvailable Destinations:")

    for number, details in destinations.items():
        print(number, "-", details["name"], "-", details["distance"], "km")

    # Ask user to select a destination

    try:
        choice = int(input("\nSelect destination (1-3): "))

        if choice in destinations:

            selected_destination = destinations[choice]

            destination_name = selected_destination["name"]
            ride_distance = selected_destination["distance"]

            # Calculate ride fare

            ride_fare = calculate_fare(ride_distance)

            # Display ride details

            print("\n----- RIDE DETAILS -----")

            print("Rider Name:", rider_name)
            print("Destination:", destination_name)
            print("Distance:", ride_distance, "km")
            print("Fare: Rs.", ride_fare)

            # Confirm the ride

            confirmation = input(
                "\nDo you want to confirm the ride? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                print("\nRide booking confirmed!")
                print("Thank you,", rider_name)
                print("Have a safe journey!")

            elif confirmation == "no":

                print("\nRide booking cancelled.")

            else:

                print("Invalid response. Please enter yes or no.")

        else:

            print("Invalid destination selection.")

    except ValueError:

        print("Please enter a valid destination number.")