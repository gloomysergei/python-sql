from ts01_productDAO import ProductDAO


class Catalog:
    def __init__(self, conn):
        self.dao = ProductDAO(conn)

    def get_product(self, name):
        product = self.dao.get_by_name(name)
        if product is None:
            raise KeyError(f'Product {name} not found')
        return product.to_dict()
