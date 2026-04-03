def garden_operations(error_name: str) -> None:
    if error_name == "value_error":
        print(int(error_name))
    elif error_name == "zd_error":
        print(10 / 0)
    elif error_name == "fnf_error":
        fd = open("missing.txt")
        fd.close()
    elif error_name == "key_error":
        dictionary = {
            "Alice": 210,
            "Bob": 90
        }
        print(dictionary["missing_plant"])


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    print()

    print("Testing ValueError...")
    try:
        garden_operations("value_error")
    except ValueError as e:
        print(f"Caught ValueError: {e}")
    print()

    print("Testing ZeroDivisionError...")
    try:
        garden_operations("zd_error")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")
    print()

    print("Testing FileNotFoundError...")
    try:
        garden_operations("fnf_error")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}")
    print()

    print("Testing KeyError...")
    try:
        garden_operations("key_error")
    except KeyError as e:
        print(f"Caught KeyError: {e}")
    print()

    print("Testing multiple errors together...")
    try:
        garden_operations("value_error")
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
