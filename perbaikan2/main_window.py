import sys

from PyQt6.QtSql import QSqlDatabase
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTabWidget,
)

from riwayat_transaksi import halaman_riwayat
from daftar_pelanggan import halaman_pelanggan
from database import buat_database


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Penjualan Pulsa")
        self.setGeometry(300, 300, 500, 600)

        # Membuat halaman
        self.riwayat = halaman_riwayat()
        self.pelanggan = halaman_pelanggan()

        # Membuat tab
        self.tabs = QTabWidget()
        self.tabs.tabBar().hide()

        self.tabs.addTab(self.riwayat, "Riwayat")
        self.tabs.addTab(self.pelanggan, "Pelanggan")

        self.setCentralWidget(self.tabs)

    # Function navigasi
    def buka_riwayat(self):
        self.tabs.setCurrentWidget(self.riwayat)

    def buka_pelanggan(self):
        self.tabs.setCurrentWidget(self.pelanggan)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    NAMA_DB = "penjualan_pulsa.sqlite"

    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName(NAMA_DB)
    db.open()

    buat_database(db)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
