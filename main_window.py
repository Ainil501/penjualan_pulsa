import sys
import os
from PyQt6.QtSql import QSqlDatabase

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTabWidget,
    QPushButton, QVBoxLayout, QWidget
)

from riwayat_transaksi import halaman_riwayat
from daftar_pelanggan import halaman_pelanggan
from pembelian_pulsa import halaman_pembelian
from detail_transaksi import halaman_detail
from database import buat_database

from riwayat_transaksi import halaman_riwayat, load_data as load_riwayat


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Penjualan Pulsa")
        self.setGeometry(300,300,500,600)


            
        # Membuat halaman
        self.riwayat = halaman_riwayat()
        self.pelanggan = halaman_pelanggan()
        self.pembelian = halaman_pembelian()
        self.detail = halaman_detail()

        # Membuat tab
        self.tabs = QTabWidget()
        self.tabs.tabBar().hide()

        self.tabs.addTab(self.riwayat, "Riwayat")
        self.tabs.addTab(self.pelanggan, "Pelanggan")
        self.tabs.addTab(self.pembelian, "Pembelian")
        self.tabs.addTab(self.detail, "Detail")

        self.setCentralWidget(self.tabs)

    # Function navigasi
    def buka_riwayat(self):
        load_riwayat()
        self.tabs.setCurrentWidget(self.riwayat)

    def buka_pelanggan(self):
        self.tabs.setCurrentWidget(self.pelanggan)

    def buka_pembelian(self):
        self.tabs.setCurrentWidget(self.pembelian)

    def buka_detail(self, id_transaksi):
        self.detail.tampilkan(id_transaksi)
        self.tabs.setCurrentWidget(self.detail)


if __name__ == "__main__":
    app = QApplication(sys.argv)


    buat_database()

    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName("penjualan_pulsa.sqlite")
    if not db.open():
        print("Gagal buka database:", db.lastError().text())

    window = MainWindow()
    window.show()
    app.exec()