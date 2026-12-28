"""Initialize the MySQL database and tables required by the Face Recognition System."""

from app_config import get_db_connection


SCHEMA_STATEMENTS = [
    """
    CREATE TABLE IF NOT EXISTS student (
        Student_ID VARCHAR(45) PRIMARY KEY,
        Name VARCHAR(100) NOT NULL,
        Department VARCHAR(45),
        Course VARCHAR(45),
        Year VARCHAR(45),
        Semester VARCHAR(45),
        Division VARCHAR(45),
        Gender VARCHAR(20),
        DOB VARCHAR(45),
        Mobile_No VARCHAR(20),
        Address VARCHAR(255),
        Roll_No VARCHAR(45),
        Email VARCHAR(100),
        Teacher_Name VARCHAR(100),
        PhotoSample VARCHAR(20)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS stdattendance (
        std_id VARCHAR(45) PRIMARY KEY,
        std_roll_no VARCHAR(45),
        std_name VARCHAR(100),
        std_time VARCHAR(45),
        std_date VARCHAR(45),
        std_attendance VARCHAR(45)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS regteach (
        fname VARCHAR(100),
        lname VARCHAR(100),
        cnum VARCHAR(30),
        email VARCHAR(100) PRIMARY KEY,
        ss_que VARCHAR(255),
        s_ans VARCHAR(255),
        pwd VARCHAR(255)
    )
    """,
]


def init_database():
    conn = get_db_connection(database=False)
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS face_recognition")
    cursor.execute("USE face_recognition")
    for stmt in SCHEMA_STATEMENTS:
        cursor.execute(stmt)
    conn.commit()
    cursor.close()
    conn.close()
    print("Database 'face_recognition' and required tables are ready.")


if __name__ == "__main__":
    init_database()
