import psycopg
from ex07_task_models import Course, Lesson
from ex07_task import save_course, find_course, get_all_courses
from psycopg.rows import dict_row

with psycopg.connect(dbname='hexlet', user='sergey') as conn:
    
    with conn.cursor() as cur:
        cur.execute("DROP TABLE IF EXISTS courses, lessons CASCADE")
        conn.commit()
        
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE courses (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                description TEXT NOT NULL);
        """)
        conn.commit()
            
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE lessons (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                text TEXT NOT NULL,
                course_id INTEGER NOT NULL,
                FOREIGN KEY (course_id) REFERENCES courses (id)
            );     
        """)
        conn.commit()
        

    course1 = Course('test_course', 'test_description')
    course2 = Course('test_course', 'test_description')
    
    course1_id = save_course(conn, course1)
    course2_id = save_course(conn, course2)
    
    found_course = find_course(conn, course1_id)

print(found_course)