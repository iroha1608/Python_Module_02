def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> None:
    if plant_name == "":
        raise ValueError("Plant name cannot be empty!")

    if water_level < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")
    elif 10 < water_level:
        raise ValueError(f"Water level {water_level} is too high(max 10)")

    if sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    elif 12 < sunlight_hours:
        raise ValueError(f"Sunlight hours {sunlight_hours} "
                         f"is too high (max 12)")

    print(f"Plant '{plant_name}' is healthy!")


def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===")
    print()

    print("Testing good values...")
    try:
        check_plant_health("tomato", 3, 3)
    except ValueError as e:
        print(f"Error: {e}")

    print()

    print("Testing empty plant name...")
    try:
        check_plant_health("", 3, 3)
    except ValueError as e:
        print(f"Error: {e}")
    print()

    print("Testing bad water level...")
    try:
        check_plant_health("banana", 15, 3)
    except ValueError as e:
        print(f"Error: {e}")
    print()

    print("Testing bad sunlight level...")
    try:
        check_plant_health("lettuce", 3, 0)
    except ValueError as e:
        print(f"Error: {e}")
    print()

    print("All error raising tests completed")


if __name__ == "__main__":
    test_plant_checks()
