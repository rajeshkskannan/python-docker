import psycopg2

def get_conn():

    return psycopg2.connect(

        dbname="testdb",

        user="postgres",

        password="admin123",

        host="localhost",

        port=5432

    )



def create_table():

    conn = get_conn()

    cur = conn.cursor()

    cur.execute("""

        CREATE TABLE IF NOT EXISTS students (

            id SERIAL PRIMARY KEY,

            name VARCHAR(100),

            age INT

        );

    """)

    conn.commit()

    conn.close()

    print("Table created")



def insert_student(name, age):

    conn = get_conn()

    cur = conn.cursor()

    cur.execute("INSERT INTO students (name, age) VALUES (%s, %s)", (name, age))

    conn.commit()

    conn.close()

    print("Inserted:", name)



def read_students():

    conn = get_conn()

    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    rows = cur.fetchall()

    conn.close()

    print("Students:", rows)



def update_student(student_id, new_age):

    conn = get_conn()

    cur = conn.cursor()

    cur.execute("UPDATE students SET age=%s WHERE id=%s", (new_age, student_id))

    conn.commit()

    conn.close()

    print("Updated ID:", student_id)



def delete_student(student_id):

    conn = get_conn()

    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=%s", (student_id,))

    conn.commit()

    conn.close()

    print("Deleted ID:", student_id)



if __name__ == "__main__":

    create_table()

    insert_student("Arjun", 21)

    insert_student("Meera", 23)

    read_students()

    update_student(1, 25)

    read_students()

    delete_student(2)

    read_students()
