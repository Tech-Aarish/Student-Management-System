import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",      # default MySQL host
        user="root",           # aapka MySQL user
        password="Asdfg@12345",  # jo password aapne MySQL me diya tha
        database="student_db"   # jis database ke saath connect karna hai
    )

    if conn.is_connected():
        print("✅ MySQL se connection successful!")

except mysql.connector.Error as e:
    print("❌ Error:", e)


