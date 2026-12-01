import sqlite3

def buat_database():
    conn = sqlite3.connect("penjualan_pulsa.sqlite")
    cursor = conn.cursor()

    cursor.execute("PRAGMA foreign_keys = ON")

    # Tabel pelanggan
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pelanggan (
            id_pelanggan INTEGER PRIMARY KEY AUTOINCREMENT,
            nama         TEXT NOT NULL,
            nomor_hp     TEXT NOT NULL,
            operator     TEXT NOT NULL
        )
    """)

    # Tabel paket
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS paket (
            id_paket    INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_paket  TEXT NOT NULL,
            nominal     INTEGER NOT NULL,
            harga       INTEGER NOT NULL
        )
    """)

    # Tabel transaksi
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transaksi (
            id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal      TEXT NOT NULL,
            id_pelanggan INTEGER NOT NULL,
            metode_bayar TEXT NOT NULL,
            status       TEXT NOT NULL,
            FOREIGN KEY (id_pelanggan) REFERENCES pelanggan(id_pelanggan)
        )
    """)

    # Tabel detail
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detail (
            id_detail    INTEGER PRIMARY KEY AUTOINCREMENT,
            id_transaksi INTEGER NOT NULL,
            id_paket     INTEGER NOT NULL,
            harga        INTEGER NOT NULL,
            FOREIGN KEY (id_transaksi) REFERENCES transaksi(id_transaksi),
            FOREIGN KEY (id_paket)     REFERENCES paket(id_paket)
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM pelanggan")
    if cursor.fetchone()[0] == 0:
        isi_data(cursor)

    conn.commit()
    conn.close()


def isi_data(cursor):
    cursor.execute("""
        INSERT INTO pelanggan (nama, nomor_hp, operator) VALUES
        ('Imam Jamaludin', '083129610626', 'Axis'),
        ('Ainil Habib',    '085646442556', 'Indosat'),
        ('Arjuna',         '085706213770', 'Indosat'),
        ('Bintang',        '0882005120232', 'Smartfren'),
        ('Atma',           '085159750611', 'Telkomsel')
    """)

    cursor.execute("""
        INSERT INTO paket (nama_paket, nominal, harga) VALUES
        ('Pulsa 5.000',    5000,   7000),
        ('Pulsa 10.000',   10000,  12000),
        ('Pulsa 20.000',   20000,  22000),
        ('Pulsa 25.000',   25000,  27000),
        ('Pulsa 50.000',   50000,  52000),
        ('Pulsa 100.000',  100000, 102000)
    """)

    cursor.execute("""
        INSERT INTO transaksi (tanggal, id_pelanggan, metode_bayar, status) VALUES
        ('2026-11-01', 1, 'Tunai',    'Berhasil'),
        ('2026-11-02', 2, 'Transfer', 'Berhasil'),
        ('2026-11-03', 3, 'E-Wallet', 'Pending'),
        ('2026-11-04', 4, 'Tunai',    'Berhasil'),
        ('2026-11-05', 5, 'Transfer', 'Gagal'),
        ('2026-11-06', 1, 'E-Wallet', 'Berhasil')
    """)

    cursor.execute("""
        INSERT INTO detail (id_transaksi, id_paket, harga) VALUES
        (1, 2, 12000),
        (2, 3, 22000),
        (3, 1, 7000),
        (4, 4, 27000),
        (5, 5, 52000),
        (6, 6, 102000)
    """)

if __name__ == "__main__":
    buat_database()
    isi_data()
    print("Database berhasil dibuat dan data berhasil dimasukkan.")
