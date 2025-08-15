# Parent Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def specs(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

# Child Class (Inheritance)
class AdvancedSmartphone(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)  # Initialize parent attributes
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"{self.brand} {self.model} takes a {self.camera_megapixels}MP photo 📸")

    # Encapsulation example: A private method
    def __optimize_storage(self):
        print("Optimizing storage for better performance... ⚡")

    def maintain(self):
        self.__optimize_storage()
        print("Maintenance complete! ✅")


# Example Usage
phone1 = Smartphone("Samsung", "A14", 64)
phone1.specs()
phone1.call("+254712345678")

phone2 = AdvancedSmartphone("iPhone", "14 Pro", 256, 48)
phone2.specs()
phone2.take_photo()
phone2.maintain()
