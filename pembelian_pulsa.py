import sqlite3

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

PREFIX_OPERATOR = {
    "Indosat": ["0814", "0815", "0816", "0855", "0856", "0857", "0858"],
    "XL": ["0817", "0818", "0819", "0859", "0878", "0877"],
    "AXIS": ["0838", "0837", "0831", "0832"],
    "by.U": ["085154", "085155", "085156", "085157", "085158"],
    "Telkomsel": ["0812", "0813", "0852", "0853", "0821", "0823", "0822", "0851"],
    "Smartfren": ["0881", "0882", "0883", "0884", "0885", "0886", "0887", "0888"],
    "Tri": ["0896", "0897", "0898", "0899", "0895"],
}


def deteksi_operator(nomor_hp):
    if len(nomor_hp) < 4:
        return ""
    for operator, daftar_prefix in PREFIX_OPERATOR.items():
        if nomor_hp[:6] in daftar_prefix or nomor_hp[:4] in daftar_prefix:
            return operator
    return "tidak diketahui"


def format_rupiah(angka):
    return f"Rp {angka:,}".replace(",", ".")


def halaman_pembelian():
    widget = QWidget()
    layout = QVBoxLayout(widget)

    def kembali():
        window = QApplication.activeWindow()
        if window:
            window.buka_riwayat()

    header_layout = QHBoxLayout()

    tombol_kembali = QPushButton("Kembali")
    tombol_kembali.clicked.connect(kembali)
    header_layout.addWidget(tombol_kembali)
    header_layout.addStretch()
    layout.addLayout(header_layout)

    layout_input_hp = QHBoxLayout()

    input_hp = QLineEdit()
    input_hp.setPlaceholderText("Masukkan nomor HP")
    input_hp.setAlignment(Qt.AlignmentFlag.AlignCenter)

    tampil_oprator = QLineEdit()
    tampil_oprator.setPlaceholderText("Operator")
    tampil_oprator.setEnabled(False)
    tampil_oprator.setFixedWidth(150)
    tampil_oprator.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout_input_hp.addWidget(tampil_oprator)
    layout_input_hp.addWidget(input_hp)

    layout.addLayout(layout_input_hp)

    def cek_operator():
        tampil_oprator.setText(deteksi_operator(input_hp.text().strip()))

    input_hp.textChanged.connect(cek_operator)

    label_paket = QLabel("Daftar Paket Pulsa")
    label_paket.setFont(QFont("Arial", 14, QFont.Weight.Bold))
    label_paket.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(label_paket)

    daftar_paket = [
        (1, "Pulsa 5.000", 7000),
        (2, "Pulsa 10.000", 12000),
        (3, "Pulsa 20.000", 22000),
        (5, "Pulsa 50.000", 52000),
        (6, "Pulsa 100.000", 102000),
    ]

    tabel_paket = QTableWidget(len(daftar_paket), 2)
    tabel_paket.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
    tabel_paket.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    tabel_paket.setShowGrid(False)
    tabel_paket.horizontalHeader().setVisible(False)
    tabel_paket.verticalHeader().setVisible(False)
    tabel_paket.horizontalHeader().setStretchLastSection(True)

    font_bold = QFont()
    font_bold.setBold(True)

    for baris, (id_paket, nama_paket, harga) in enumerate(daftar_paket):
        item_paket = QTableWidgetItem(nama_paket)
        item_paket.setFont(font_bold)

        item_harga = QTableWidgetItem(format_rupiah(harga))
        item_harga.setTextAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

        tabel_paket.setItem(baris, 0, item_paket)
        tabel_paket.setItem(baris, 1, item_harga)

    layout.addWidget(tabel_paket)

    pembayaran_layout = QHBoxLayout()

    metode_bayar = QComboBox()
    metode_bayar.addItems(["Transfer", "Tunai", "E-Wallet"])
    pembayaran_layout.addWidget(metode_bayar)

    label_total = QLabel("Total bayar")
    label_total.setFont(font_bold)
    pembayaran_layout.addWidget(label_total)

    tampil_total = QLineEdit()
    tampil_total.setEnabled(False)
    pembayaran_layout.addWidget(tampil_total)

    layout.addLayout(pembayaran_layout)

    tombol_bayar = QPushButton("Bayar")
    tombol_bayar.setFont(font_bold)

    layout.addWidget(tombol_bayar)

    def pilih_paket(baris):
        harga = daftar_paket[baris][2]
        tampil_total.setText(format_rupiah(harga))

    tabel_paket.cellClicked.connect(pilih_paket)

    def proses_beli():
        nomor_hp = input_hp.text().strip()
        paket_dipilih = tabel_paket.currentRow()

        if not nomor_hp:
            QMessageBox.warning(widget, "Peringatan", "Nomor HP harus diisi.")
            return

        if paket_dipilih < 0:
            QMessageBox.warning(widget, "Peringatan", "Silakan pilih paket pulsa.")
            return

        id_paket, nama_paket, harga = daftar_paket[paket_dipilih]
        oprator = deteksi_operator(nomor_hp)

        conn = sqlite3.connect("penjualan_pulsa.sqlite")
        try:
            cur = conn.cursor()

            cur.execute(
                "SELECT id_pelanggan FROM pelanggan WHERE nomor_hp = ?", (nomor_hp,)
            )
            result = cur.fetchone()
            if result:
                id_pelanggan = result[0]
            else:
                cur.execute(
                    "INSERT INTO pelanggan (nama, nomor_hp, operator) VALUES (?, ?, ?)",
                    ("Pelanggan Baru", nomor_hp, oprator),
                )
                id_pelanggan = cur.lastrowid

            cur.execute(
                "INSERT INTO transaksi (tanggal, id_pelanggan, metode_bayar, status) VALUES (date('now', 'localtime'), ?, ?, ?)",
                (id_pelanggan, metode_bayar.currentText(), "Selesai"),
            )
            id_transaksi = cur.lastrowid

            cur.execute(
                "INSERT INTO detail (id_transaksi, id_paket, harga) VALUES (?, ?, ?)",
                (id_transaksi, id_paket, harga),
            )

            conn.commit()
        finally:
            conn.close()

        QMessageBox.information(
            widget,
            "Pembelian Berhasil",
            f"Pembelian pulsa {nama_paket} untuk nomor {nomor_hp} berhasil.",
        )

        input_hp.clear()
        tampil_total.clear()
        tabel_paket.clearSelection()
        tabel_paket.setCurrentCell(-1, -1)

        window = QApplication.activeWindow()
        if window:
            window.buka_detail(id_transaksi)

    tombol_bayar.clicked.connect(proses_beli)

    return widget
