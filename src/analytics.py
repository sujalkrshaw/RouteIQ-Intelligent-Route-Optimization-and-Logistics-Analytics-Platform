def calculate_eta(distance):

    average_speed = 40

    return round(
        distance / average_speed * 60,
        2
    )


def calculate_cost(distance):

    fuel_cost_per_km = 5

    return round(
        distance * fuel_cost_per_km,
        2
    )


def carbon_emission(distance):

    emission_per_km = 0.12

    return round(
        distance * emission_per_km,
        2
    )


if __name__ == "__main__":

    distance = 18

    print("ETA:",
          calculate_eta(distance),
          "minutes")

    print("Cost: ₹",
          calculate_cost(distance))

    print("CO₂:",
          carbon_emission(distance),
          "kg")