class Product:
    def __init__(self, id, name, description, price):
        self.id = id
        self.name = name
        self.description = description
        self.price = price

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
        }

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return (
            self.id,
            self.name,
            self.description,
            self.price,
        ) == (
            other.id,
            other.name,
            other.description,
            other.price,
        )

    def __repr__(self):
        return (
            f'Product(id={self.id!r}, name={self.name!r}, '
            f'description={self.description!r}, price={self.price!r})'
        )
