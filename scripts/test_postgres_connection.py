import psycopg2

# ---------------------------
# 🔹 Database Credentials
# ---------------------------
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "ai_agent_db"
DB_USER = "postgres"
DB_PASSWORD = "996765"   # <-- change this

try:
    # ---------------------------
    # 🔹 Connect to PostgreSQL
    # ---------------------------
    connection = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

    print("✅ Database connection successful!")

    cursor = connection.cursor()

    # ---------------------------
    # 🔹 Fetch Data
    # ---------------------------
    cursor.execute("SELECT * FROM public.my_table ORDER BY id ASC;")
    rows = cursor.fetchall()

    print("\n📊 Data from my_table:\n")

    for row in rows:
        print(row)

    cursor.close()
    connection.close()
    print("\n✅ Connection closed.")

except Exception as e:
    print("❌ Error connecting to database:")
    print(e)