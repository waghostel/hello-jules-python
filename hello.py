def get_greeting(name: str = "world") -> str:
    return f"Hello, {name}!"


def main() -> None:
    print(get_greeting())


if __name__ == "__main__":
    main()
