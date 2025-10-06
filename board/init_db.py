import os
import psycopg2

def init_db():
    # Buat koneksi ke database PostgreSQL
    conn = psycopg2.connect(
        host="localhost",
        database="flask_db",
        user="postgres",
        password="MyWorldIsArt1",
        port="5432"
    )
    cur = conn.cursor()

    # Hapus tabel jika sudah ada
    cur.execute("DROP TABLE IF EXISTS post;")

    # Buat tabel baru
    cur.execute("""
        CREATE TABLE post (
            id SERIAL PRIMARY KEY,
            created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            author TEXT NOT NULL,
            message TEXT NOT NULL
        );
    """)

    # Simpan perubahan
    conn.commit()

    # Tutup koneksi
    cur.close()
    conn.close()
    print("Database initialized!")

if __name__ == "__main__":
    init_db()
