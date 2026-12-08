import sqlite3

NAMA_DB = "penjualan_pulsa.sqlite"

def buat_database(cursor):

    cursor.execute("PRAGMA foreign_keys = ON")

    # Tabel pelanggan
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pelanggan (
            id_pelanggan INTEGER PRIMARY KEY AUTOINCREMENT,
            nama         TEXT NOT NULL,
            nomor_hp     TEXT NOT NULL
        )
    """)

    # Tabel paket
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS paket (
            id_paket INTEGER PRIMARY KEY AUTOINCREMENT,
            nominal  INTEGER NOT NULL
        )
    """)

    # Tabel transaksi
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transaksi (
            id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal      TEXT NOT NULL,
            id_pelanggan INTEGER NOT NULL,
            id_paket     INTEGER NOT NULL,
            metode_bayar TEXT NOT NULL,
            status       TEXT NOT NULL,
            total_bayar  INTEGER NOT NULL,
            FOREIGN KEY (id_pelanggan) REFERENCES pelanggan(id_pelanggan),
            FOREIGN KEY (id_paket)     REFERENCES paket(id_paket)
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM pelanggan")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
                INSERT INTO pelanggan (nama, nomor_hp) VALUES
                ('Imam Jamaludin', '083129610626'),
                ('Ainil Habib',    '085646442556'),
                ('Arjuna',         '085706213770'),
                ('Bintang',        '0882005120232'),
                ('Atma',           '085159750611')
        """)

    cursor.execute("SELECT COUNT(*) FROM paket")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
                INSERT INTO paket (nominal) VALUES
                (5000), (10000), (20000), (25000), (50000), (100000)
            """)

    cursor.execute("SELECT COUNT(*) FROM transaksi")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO transaksi (tanggal, id_pelanggan, id_paket, metode_bayar, status, total_bayar) VALUES
            ('2026-11-01', 1, 2, 'Tunai',    'Berhasil', 12000),
            ('2026-11-02', 2, 3, 'Transfer', 'Berhasil', 22000),
            ('2026-11-03', 3, 1, 'Transfer', 'Pending',  7000),
            ('2026-11-04', 4, 4, 'Tunai',    'Berhasil', 27000),
            ('2026-11-05', 5, 5, 'Transfer', 'Gagal',    52000),
            ('2026-11-06', 1, 6, 'Transfer', 'Berhasil', 102000)
        """)

    conn.commit()



conn = sqlite3.connect(NAMA_DB)
cursor = conn.cursor()

buat_database(cursor)
print("Database berhasil dibuat dan data berhasil dimasukkan.")


print("\n=== TABEL PELANGGAN ===")
print("ID | Nama | Nomor HP")
cursor.execute("SELECT * FROM pelanggan")
for baris in cursor.fetchall():
    print(baris[0], "|", baris[1], "|", baris[2])


print("\n=== TABEL TRANSAKSI ===")
print("ID | Tanggal | ID Pelanggan | ID Paket | Metode Bayar | Status | Total Bayar")
cursor.execute("SELECT * FROM transaksi")
for baris in cursor.fetchall():
    print(baris[0], "|", baris[1], "|", baris[2], "|", baris[3], "|",
          baris[4], "|", baris[5], "|", baris[6])


print("\n=== TABEL PAKET ===")
print("ID | Nominal")
cursor.execute("SELECT * FROM paket")
for baris in cursor.fetchall():
    print(baris[0], "|", baris[1])

