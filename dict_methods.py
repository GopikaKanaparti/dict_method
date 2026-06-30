class DictionaryManager:

    def __init__(self):
        # Create an empty dictionary
        self.dictionary = {}

    def add(self, key, value):
        self.dictionary[key] = value

    def remove(self, key):
        if key in self.dictionary:
            del self.dictionary[key]
        else:
            print("Key not found")

    def update(self, key, value):
        if key in self.dictionary:
            self.dictionary[key] = value
        else:
            print("Key not found")

    def get(self, key):
        if key in self.dictionary:
            return self.dictionary[key]
        else:
            return "Key not found"


def main():
    d = DictionaryManager()

    # Add key-value pairs
    d.add("Name", "Rahul")
    d.add("Age", 20)
    d.add("City", "Hyderabad")
    print("Dictionary:", d.dictionary)

    # Update a value
    d.update("Age", 21)
    print("After Update:", d.dictionary)

    # Get a value
    print("Name:", d.get("Name"))

    # Remove a key
    d.remove("City")
    print("After Remove:", d.dictionary)


if __name__ == "__main__":
    main()
