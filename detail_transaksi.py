import sqlite3

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication, QLabel, QPushButton, QVBoxLayout, QWidget
)


def ambil_transaksi(id_transaksi):
    conn = sqlite3.connect("penjualan_pulsa.sqlite")
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT t.id_transaksi, t.tanggal, t.status, t.metode_bayar,
                   pl.nama, pl.nomor_hp,
                   p.nama_paket, p.nominal, d.harga
            FROM transaksi t
            JOIN pelanggan pl ON pl.id_pelanggan = t.id_pelanggan
            JOIN detail d     ON d.id_transaksi  = t.id_transaksi
            JOIN paket p      ON p.id_paket      = d.id_paket
            WHERE t.id_transaksi = ?
        """, (id_transaksi,))
        return cur.fetchone()
    finally:
        conn.close()


def rupiah(angka):
    return f"{angka:,}".replace(",", ".")


def halaman_detail():

    widget = QWidget()
    layout = QVBoxLayout()

    btn_kembali = QPushButton("Kembali")

    def kembali():
        window = QApplication.activeWindow()
        window.buka_riwayat()

    btn_kembali.clicked.connect(kembali)

    judul = QLabel("Halaman Detail")
    judul.setFont(QFont("Arial", 24))
    judul.setAlignment(Qt.AlignmentFlag.AlignCenter)

    label_id = QLabel("ID Transaksi: Belum dipilih")
    label_tanggal = QLabel("Tanggal: -")
    label_status = QLabel("Status: -")
    label_metode = QLabel("Metode Bayar: -")
    label_nama = QLabel("Nama: -")
    label_hp = QLabel("Nomor HP: -")
    label_paket = QLabel("Nama Paket: -")
    label_nominal = QLabel("Nominal: -")
    label_total = QLabel("Total Bayar: -")

    semua_label = [label_id, label_tanggal, label_status, label_metode,
                   label_nama, label_hp, label_paket, label_nominal,
                   label_total]

    def tampilkan(id_transaksi):
        row = ambil_transaksi(id_transaksi)

        if row is None:
            label_id.setText("ID Transaksi: Tidak ditemukan")
            label_tanggal.setText("Tanggal: -")
            label_status.setText("Status: -")
            label_metode.setText("Metode Bayar: -")
            label_nama.setText("Nama: -")
            label_hp.setText("Nomor HP: -")
            label_paket.setText("Nama Paket: -")
            label_nominal.setText("Nominal: -")
            label_total.setText("Total Bayar: -")
            return

        (id_, tanggal, status, metode, nama, hp,
         paket, nominal, harga) = row

        label_id.setText(f"ID Transaksi: {id_}")
        label_tanggal.setText(f"Tanggal: {tanggal}")
        label_status.setText(f"Status: {status}")
        label_metode.setText(f"Metode Bayar: {metode}")
        label_nama.setText(f"Nama: {nama}")
        label_hp.setText(f"Nomor HP: {hp}")
        label_paket.setText(f"Nama Paket: {paket}")
        label_nominal.setText(f"Nominal: Rp {rupiah(nominal)}")
        label_total.setText(f"Total Bayar: Rp {rupiah(harga)}")

    layout.addWidget(btn_kembali)
    layout.addWidget(judul)
    for lbl in semua_label:
        layout.addWidget(lbl)
    layout.addStretch()

    widget.setLayout(layout)
    widget.tampilkan = tampilkan

    return widget
