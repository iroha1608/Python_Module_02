def water_plants(plant_list: list) -> None:
    try:
        print("Opening watering system")
        for plant in plant_list:
            print("Watering " + plant)
        print("Watering completed successfully!")

    except TypeError:
        print(f"Error: Cannot water {plant} - invalid plant!")

    except Exception as e:
        print(f"Unexcepted Error: {e}")

    finally:
        print("Closing watering system (cleanup)")


def test_watering_system():
    plants_well = [
        "tomato",
        "lettuce",
        "carrots"
        ]
    plants_bad = [
        "tomato",
        None,
        "carrots"
        ]

    print("=== Garden Watering System ===")

    print("\nTesting normal watering...")
    water_plants(plants_well)

    print("\nTesting with error...")
    water_plants(plants_bad)

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
