class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class Plant():
    def __init__(self, name: str, water_level: int, sunlight: int) -> None:
        self._name = name
        self._water_level = water_level
        self._sunlight = sunlight


class GardenManager():
    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.plants = []

    def add_plant(self, plant: Plant) -> None:
        if not plant or plant._name == "":
            raise PlantError("Plant name cannot be empty!")

        self.plants.append(plant)
        print(f"Added {plant._name} successfully")

    def watering_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant._name}")
            print("success")
            # raise GardenError("Not enough water in tank")
        except Exception as e:
            raise e
        finally:
            print("Closing watering system (cleanup)")

    def health_check_plant(self) -> None:
        for plant in self.plants:
            try:
                if 10 < plant._water_level:
                    raise WaterError(f"Water level {plant._water_level} is too"
                                     f" high (max 10)")
                if plant._sunlight < 0:
                    raise PlantError("sunlight cannot be negative")
                print(f"{plant._name}: healthy (water: {plant._water_level}, "
                      f"sun: {plant._sunlight})")
            except (WaterError, PlantError) as e:
                print(f"Error checking {plant._name}: {e}")


def test_garden_management():
    alice_garden = GardenManager("Alice")
    plants_for_alice = [
            Plant("tomato", 5, 8),
            Plant("lettuce", 15, 6),
            Plant("", 7, 7)
        ]
    print("=== Garden Management System ===")

    print("\nAdding plants to garden...")
    for plant in plants_for_alice:
        try:
            alice_garden.add_plant(plant)
        except PlantError as e:
            print(f"Error adding plant: {e}")

    print("\nWatering plants...")
    alice_garden.watering_plants()

    print("\nCecking plant health...")
    alice_garden.health_check_plant()

    print("\nTesting error recovery")
    try:
        raise GardenError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")

    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
