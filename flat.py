import property as prop


class Flat(prop.Property):
    def __init__(self, area, rooms, price, address, floor):
        super().__init__(area, rooms, price, address)
        self.floor = floor

    def __str__(self):
        return (f"Mieszkanie: \n"
                f"Powierzchnia: {self.area} m2\n"
                f"Liczba pokoi: {self.rooms}\n"
                f"Cena: {self.price} zł\n"
                f"Adres: {self.address}\n"
                f"Piętro: {self.floor}")
