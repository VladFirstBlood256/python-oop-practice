class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def is_adult(self) -> bool:
        return self.age >= 18


def main():
    person = Person("Vlad", 16)
    print(f"{person.name} adult: {person.is_adult()}")


if __name__ == "__main__":
    main()
