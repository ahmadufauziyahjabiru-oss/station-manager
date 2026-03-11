from models import FuelDispenser, CarWash


def main():

    # Create different station assets
    fuel1 = FuelDispenser("Fuel Pump 1", 500, 650)
    fuel2 = FuelDispenser("Fuel Pump 2", 300, 650)

    wash1 = CarWash("Car Wash A", 40, 2000)
    wash2 = CarWash("Car Wash B", 25, 2000)

    # Store them in a list
    assets = [fuel1, fuel2, wash1, wash2]

    total_revenue = 0

    # Loop through assets and calculate revenue
    for asset in assets:
        revenue = asset.calculate_revenue()
        print(f"{asset.name} revenue: ₦{revenue}")
        total_revenue += revenue

    print("\nTotal Station Revenue:", "₦", total_revenue)


if __name__ == "__main__":
    main()