class Property:
    area: float
    rooms: int
    price: float
    address: str

    def __init__(self,
                 area,
                 rooms,
                 price,
                 address):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address
