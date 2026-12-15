from psycopg.rows import namedtuple_row
from ts01_product import Product


class ProductDAO:
    def __init__(self, conn):
        self.conn = conn

    def get_by_name(self, name):
        with self.conn.cursor(row_factory=namedtuple_row) as cur:
            cur.execute(
                'SELECT id, name, description, price '
                'FROM products WHERE name = %s;',
                (name,),
            )
            row = cur.fetchone()
        if row is None:
            return None
        return Product(
            id=row.id,
            name=row.name,
            description=row.description,
            price=row.price,
        )