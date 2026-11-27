import psycopg
from psycopg.rows import dict_row

def create_post(conn, post):
    sql_post = """
        INSERT INTO posts(title, content, author_id)
        VALUES (%s, %s, %s)
        RETURNING *;
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(sql_post, (post['title'], post['content'], post['author_id']))
        row = cur.fetchone()
    conn.commit()
    return row['id']

def add_comment(conn, comment):
    sql_comment = """
        INSERT INTO comments(post_id, author_id, content)
        VALUES (%s, %s, %s)
        RETURNING *;
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(sql_comment, (comment['post_id'], comment['author_id'], comment['content']))
        row = cur.fetchone()
    conn.commit()
    return row['id']
    
def get_latest_posts(conn, n):
    sql_post_com = """
        SELECT p.id, p.title, p.content, p.author_id, p.created_at,
               c.id AS c_id, c.author_id AS c_author_id, c.content AS c_content, c.created_at AS c_created_at
        FROM (SELECT * FROM posts ORDER BY id DESC LIMIT %s) AS p
        LEFT JOIN comments AS c ON p.id = c.post_id
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(sql_post_com, (n,))
        rows = cur.fetchall()
    conn.commit()
    
    posts = {}
    for r in rows:
        post_id = r['id']
        if post_id not in posts:
            posts[post_id] = {
                'id': r['id'],
                'title':r['title'],
                'content':r['content'],
                'author_id':r['author_id'],
                'created_at':r['created_at'],
                'comments': []
            }
            
        if r['c_id'] is not None: # пост без комментариев → LEFT JOIN даёт NULL
            posts[post_id]['comments'].append({
                'id':r['c_id'],
                'author_id': r['c_author_id'],
                'content': r['c_content'],
                'created_at':r['c_created_at'],
                })
            
    return list(posts.values())