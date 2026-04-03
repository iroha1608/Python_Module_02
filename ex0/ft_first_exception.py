def ft_first_exception(temp_str) -> None:
    try:
        tmp = int(temp_str)
    except ValueError:
        raise ValueError(f"'{temp_str}' is not a valid number")

    if tmp < 0:
        raise ValueError(f"{tmp}℃  is too cold for plants (min 0℃ )")
    elif 40 < tmp:
        raise ValueError(f"{tmp}℃  is too hot for plants (max 40℃ )")


def test_temperature_input() -> None:
    test_case = [
        "25",
        "abc",
        "100",
        "-50"
    ]
    print("=== Garden Temperature Checker ===")
    for temp_str in test_case:
        print()
        print(f"Testing temperature: {temp_str}")
        try:
            ft_first_exception(temp_str)
            print(f"Temperature {temp_str}℃  is perfect for plants!")
        except ValueError as e:
            print(f"Error: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
