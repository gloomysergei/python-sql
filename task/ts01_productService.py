import psycopg
from ts01_catalog import Catalog

# создание соединения с базой данных
with psycopg.connect(dbname='hexlet', user='sergey') as conn:
    # создание таблицы products
    with conn.cursor() as cur:
        cur.execute('DROP TABLE IF EXISTS products CASCADE')
        cur.execute(
            """
            CREATE TABLE products (
                id serial PRIMARY KEY,
                name varchar(255) UNIQUE NOT NULL,
                description varchar(255),
                price integer
            );
            """
        )

    # наполнение таблицы данными
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO products (name, description, price) VALUES
            ('banana', 'yellow fruit', 50),
            ('apple', 'red fruit', 60),
            ('orange', 'orange citrus fruit', 40),
            ('strawberry', 'small red fruit', 70),
            ('pineapple', 'tropical fruit with spiky skin', 80),
            ('watermelon', 'large green striped fruit', 30),
            ('kiwi', 'small brown fuzzy fruit', 65),
            ('grape', 'small round fruit growing in bunches', 55),
            ('cherry', 'small round red fruit with pit', 75),
            ('pear', 'pear-shaped fruit with sweet white flesh', 45);
            """
        )

    catalog = Catalog(conn)
    print(catalog.get_product('kiwi'))
