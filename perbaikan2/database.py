
from PyQt6.QtSql import QSqlDatabase, QSqlQuery


def buat_database(db):

    query = QSqlQuery(db)

    query.exec("PRAGMA foreign_keys = ON")

    query.exec("""
        CREATE TABLE IF NOT EXISTS pelanggan (
            id_pelanggan INTEGER PRIMARY KEY AUTOINCREMENT,
            nama         TEXT NOT NULL,
            nomor_hp     TEXT NOT NULL
        )
    """)

    query.exec("""
        CREATE TABLE IF NOT EXISTS paket (
            id_paket INTEGER PRIMARY KEY AUTOINCREMENT,
            nominal  INTEGER NOT NULL
        )
    """)

    query.exec("""
        CREATE TABLE IF NOT EXISTS transaksi (
            id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal      TEXT NOT NULL,
            id_pelanggan INTEGER NOT NULL,
            id_paket     INTEGER NOT NULL,
            metode_bayar TEXT NOT NULL,
            status       TEXT NOT NULL,
            total_bayar  INTEGER NOT NULL,
            FOREIGN KEY (id_pelanggan) REFERENCES pelanggan(id_pelanggan),
            FOREIGN KEY (id_paket) REFERENCES paket(id_paket)
        )
    """)

    query.exec("SELECT COUNT(*) FROM pelanggan")
    query.next()

    if query.value(0) == 0:
        isi_data(db)


def isi_data(db):

    query = QSqlQuery(db)

    query.exec("""
        INSERT INTO pelanggan (nama, nomor_hp) VALUES
        ('Imam Jamaludin', '083129610626'),
        ('Ainil Habib',    '085646442556'),
        ('Arjuna',         '085706213770'),
        ('Bintang',        '0882005120232'),
        ('Atma',           '085159750611')
    """)

    query.exec("""
        INSERT INTO paket (nominal) VALUES
        (5000), (10000), (20000), (25000), (50000), (100000)
    """)

    query.exec("""
        INSERT INTO transaksi (
            tanggal, id_pelanggan, id_paket,
            metode_bayar, status, total_bayar
        ) VALUES
        ('2026-11-01', 1, 2, 'Tunai',    'Berhasil', 12000),
        ('2026-11-02', 2, 3, 'Transfer', 'Berhasil', 22000),
        ('2026-11-03', 3, 1, 'Transfer', 'Pending',  7000),
        ('2026-11-04', 4, 4, 'Tunai',    'Berhasil', 27000),
        ('2026-11-05', 5, 5, 'Transfer', 'Gagal',    52000),
        ('2026-11-06', 1, 6, 'Transfer', 'Berhasil', 102000)
    """)


if __name__ == "__main__":

    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName("penjualan_pulsa.sqlite")

    if not db.open():
        print("Gagal membuka database:", db.lastError().text())
        exit(1)

    buat_database(db)

    print("Database berhasil dibuat dan data berhasil dimasukkan.")

    query = QSqlQuery(db)

    print("\n=== TABEL PELANGGAN ===")
    print("ID | Nama | Nomor HP")

    query.exec("SELECT * FROM pelanggan")

    while query.next():
        print(
            query.value(0), "|",
            query.value(1), "|",
            query.value(2)
        )

    print("\n=== TABEL TRANSAKSI ===")
    print("ID | Tanggal | ID Pelanggan | ID Paket | Metode Bayar | Status | Total Bayar")

    query.exec("SELECT * FROM transaksi")

    while query.next():
        print(
            query.value(0), "|",
            query.value(1), "|",
            query.value(2), "|",
            query.value(3), "|",
            query.value(4), "|",
            query.value(5), "|",
            query.value(6)
        )

    print("\n=== TABEL PAKET ===")
    print("ID | Nominal")

    query.exec("SELECT * FROM paket")

    while query.next():
        print(query.value(0), "|", query.value(1))

    db.close()
