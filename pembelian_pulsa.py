from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

prefix_opretor = {
    "Telkomsel": ["0814", "0815", "0816", "0855", "0856", "0857", "0858"],
    "XL": ["0817", "0818", "0819", "0859", "0878", "0877"],
    "AXIS": ["0838", "0837", "0831", "0832"],
    "Telkomsel": ["0812", "0813", "0852", "0853", "0821", "0823", "0822", "0851"],
    "Smartfren": ["0881", "0882", "0883", "0884", "0885", "0886", "0887", "0888"],
    "Tri": ["0896", "0897", "0898", "0899", "0895"],
    "by.U": ["085154", "085155", "085156", "085157", "085158"],
}


def deteksi_opretor(nomor_hp):
    prefix = nomor_hp[:4]
    for operator, daftar_prefix in prefix_opretor.items():
        if prefix in daftar_prefix:
            return operator
    return "Tidak diketahui"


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

    input_hp = QLineEdit()
    input_hp.setPlaceholderText("Masukkan nomor HP")
    input_hp.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(input_hp)

    label_paket = QLabel("Daftar Paket Pulsa")
    label_paket.setFont(QFont("Arial", 14, QFont.Weight.Bold))
    label_paket.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(label_paket)

    daftar_paket = [
        ("Pulsa 5.000", 7000),
        ("Pulsa 10.000", 12000),
        ("Pulsa 20.000", 22000),
        ("Pulsa 50.000", 52000),
        ("Pulsa 100.000", 102000),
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

    for row, (nominal, harga) in enumerate(daftar_paket):
        item_paket = QTableWidgetItem(nominal)
        item_paket.setFont(font_bold)

        item_harga = QTableWidgetItem(f"Rp {harga:,}")
        item_harga.setTextAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

        tabel_paket.setItem(row, 0, item_paket)
        tabel_paket.setItem(row, 1, item_harga)

    layout.addWidget(tabel_paket)

    pembayaran_layout = QHBoxLayout()

    metode_bayar = QComboBox()
    metode_bayar.addItems(["Transfer", "Tunai"])
    pembayaran_layout.addWidget(metode_bayar)

    label_total = QLabel("Total bayar")
    label_total.setFont(font_bold)
    pembayaran_layout.addWidget(label_total)

    input_total = QLineEdit()
    input_total.setEnabled(False)
    pembayaran_layout.addWidget(input_total)

    layout.addLayout(pembayaran_layout)

    tombol_bayar = QPushButton("Bayar")
    tombol_bayar.setFont(font_bold)
    layout.addWidget(tombol_bayar)

    def pilih_paket(row, column):
        harga_pilih = tabel_paket.item(row, 1).text()
        input_total.setText(harga_pilih)

    tabel_paket.cellClicked.connect(pilih_paket)

    return widget
