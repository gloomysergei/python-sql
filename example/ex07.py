from ex07_models import User
from  ex07_db import get_connection, save_user, commit, find_user

conn = get_connection()

user = User(username = 'Sergey Jkovlew', phone = '123456789')
print(user.id)

new_user = save_user(conn, user)
commit(conn)
print(new_user.id)

found_user= find_user(conn, 4)
commit(conn)
print(found_user)

conn.close()