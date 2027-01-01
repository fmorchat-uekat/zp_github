import property as prop


class House(prop.Property):
    def __init__(self, area, rooms, price, address, plot):
        super().__init__(area, rooms, price, address)
        self.plot = plot

    def __str__(self):
        return (f"Dom: \n"
                f"Powierzchnia: {self.area} m2\n"
                f"Liczba pokoi: {self.rooms}\n"
                f"Cena: {self.price} zł\n"
                f"Adres: {self.address}\n"
                f"Powierzchnia działki: {self.plot} m2")
