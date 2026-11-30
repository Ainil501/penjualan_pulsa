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

    conn.commit()
    conn.close()


def isi_data():
    conn = sqlite3.connect("penjualan_pulsa.sqlite")
    cursor = conn.cursor()

    cursor.execute("PRAGMA foreign_keys = ON")

    cursor.execute("SELECT COUNT(*) FROM pelanggan")
    if cursor.fetchone()[0] > 0:
        print("Data sudah ada, insert dilewati.")
        conn.close()
        return

    # Insert pelanggan
    cursor.execute("""
        INSERT INTO pelanggan (nama, nomor_hp, operator) VALUES
        ('Budi Santoso',   '081234567801', 'Telkomsel'),
        ('Siti Aminah',    '085234567802', 'Indosat'),
        ('Agus Wijaya',    '087834567803', 'XL'),
        ('Dewi Lestari',   '089534567804', 'Tri'),
        ('Rizky Pratama',  '081334567805', 'Telkomsel'),
        ('Nur Hidayah',    '085334567806', 'Indosat')
    """)

    # Insert paket
    cursor.execute("""
        INSERT INTO paket (nama_paket, nominal, harga) VALUES
        ('Pulsa 5.000',    5000,   6500),
        ('Pulsa 10.000',   10000,  11500),
        ('Pulsa 25.000',   25000,  26500),
        ('Pulsa 50.000',   50000,  51500),
        ('Pulsa 100.000',  100000, 101500),
        ('Pulsa 20.000',   20000,  21500)
    """)

    # Insert transaksi
    cursor.execute("""
        INSERT INTO transaksi (tanggal, id_pelanggan, metode_bayar, status) VALUES
        ('2026-11-01', 1, 'Tunai',    'Berhasil'),
        ('2026-11-02', 2, 'Transfer', 'Berhasil'),
        ('2026-11-03', 3, 'E-Wallet', 'Pending'),
        ('2026-11-04', 4, 'Tunai',    'Berhasil'),
        ('2026-11-05', 5, 'Transfer', 'Gagal'),
        ('2026-11-06', 1, 'E-Wallet', 'Berhasil')
    """)

    # Insert detail
    cursor.execute("""
        INSERT INTO detail (id_transaksi, id_paket, harga) VALUES
        (1, 2, 11500),
        (2, 3, 26500),
        (3, 1, 6500),
        (4, 4, 51500),
        (5, 5, 101500),
        (6, 6, 21500)
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    buat_database()
    isi_data()
    print("Database berhasil dibuat dan data berhasil dimasukkan.")
