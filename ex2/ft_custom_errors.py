class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def main():
    print("=== Custom Garden Errors Demo ===")
    print()

    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!", 128, 256, 512)
    except PlantError as e:
        print("Context:", e.__context__)
        print("cause:", e.__cause__)
        print("suppress_context:", e.__suppress_context__)
        print("args:", e.args)
        print(f"Caught PlantError: {e}")
        print()

    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"Caught WaterError: {e}")
        print()

    print("Testing catching all garden errors...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as e:
        print(f"Caught a garden error: {e}")
    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as e:
        print(f"Caught a garden error: {e}")
        print()

    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
