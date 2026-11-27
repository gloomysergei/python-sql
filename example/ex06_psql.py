import psycopg
from ex06 import create_post, add_comment, get_latest_posts
from psycopg.rows import dict_row

with psycopg.connect(dbname='hexlet', user='sergey') as conn:
    
    with conn.cursor() as cur:
        cur.execute("DROP TABLE IF EXISTS posts, comments CASCADE")
        conn.commit()
     
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE posts (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                content TEXT NOT NULL,
                author_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        conn.commit()
        
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE comments (
                id SERIAL PRIMARY KEY,
                post_id INTEGER NOT NULL,
                author_id INTEGER NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
            );     
        """)
        conn.commit()
            
    post = {'title': 'My Super Post', 'content': 'text', 'author_id': 42}
    
    print(create_post(conn, post)) # 1
    
    comment = {'post_id': 1, 'author_id': 42, 'content': 'wow such post'}
    print(add_comment(conn, comment)) # 1
    
    print(get_latest_posts(conn, 1))
