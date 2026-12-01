from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtSql import QSqlQuery, QSqlTableModel
from PyQt6.QtWidgets import (
    QApplication, QDataWidgetMapper, QFormLayout, QHBoxLayout, QLabel,
    QLineEdit, QMessageBox, QPushButton, QVBoxLayout, QWidget
)

PREFIX_OPERATOR = {
    "Telkomsel": ["0811", "0812", "0813", "0821", "0822", "0823", "0851", "0852", "0853"],
    "Indosat": ["0814", "0815", "0816", "0855", "0856", "0857", "0858"],
    "XL": ["0817", "0818", "0819", "0859", "0877", "0878"],
    "Tri": ["0895", "0896", "0897", "0898", "0899"],
    "Smartfren": ["0881", "0882", "0883", "0884", "0885", "0886", "0887", "0888", "0889"],
}


def cari_operator(nomor):
    prefix = nomor[:4]
    for operator, daftar in PREFIX_OPERATOR.items():
        if prefix in daftar:
            return operator
    return ""


def format_hp(nomor):
    # nomor disimpan sebagai INTEGER, jadi angka 0 di depan perlu ditambahkan lagi
    if nomor is None:
        return ""
    teks = str(nomor)
    return teks if teks.startswith("0") else "0" + teks


def buat_tabel_kontak():
    # database sudah dibuka di database.py, jadi di sini hanya membuat tabel
    q = QSqlQuery()
    q.exec("""CREATE TABLE IF NOT EXISTS kontak (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT,
                nomor_hp INTEGER,
                operator TEXT)""")


def halaman_pelanggan():
    widget = QWidget()

    layout = QVBoxLayout()

    btn = QPushButton("Kembali")

    def navigasi():
        window = QApplication.activeWindow()
        window.buka_riwayat()

    btn.clicked.connect(navigasi)

    layout.addWidget(btn)
    layout.addWidget(QLabel("Halaman pelanggan"))

    buat_tabel_kontak()

    # ---- pencarian nama (seperti tableview_querymodel_search) ----
    cari = QLineEdit()
    cari.setPlaceholderText("Cari nama...")
    layout.addWidget(cari)

    # ---- input form (seperti widget_mapper_controls) ----
    input_id = QLineEdit()
    input_id.setEnabled(False)
    input_nama = QLineEdit()
    input_hp = QLineEdit()
    input_hp.setValidator(
        QRegularExpressionValidator(QRegularExpression(r"\d{0,13}"), widget)
    )
    input_operator = QLineEdit()
    input_operator.setEnabled(False)

    form = QFormLayout()
    form.addRow(QLabel("id"), input_id)
    form.addRow(QLabel("nama"), input_nama)
    form.addRow(QLabel("nomor hp"), input_hp)
    form.addRow(QLabel("operator"), input_operator)
    layout.addLayout(form)

    # ---- model dan mapper ----
    model = QSqlTableModel(widget)
    model.setTable("kontak")
    model.select()

    mapper = QDataWidgetMapper(widget)
    mapper.setModel(model)
    mapper.addMapping(input_id, 0)
    mapper.addMapping(input_nama, 1)
    mapper.addMapping(input_hp, 2)
    mapper.addMapping(input_operator, 3)

    def update_operator(teks):
        input_operator.setText(cari_operator(teks))

    def tampilkan_hp():
        row = mapper.currentIndex()
        if row < 0:
            return
        nomor = model.index(row, 2).data()
        input_hp.setText(format_hp(nomor))

    def cari_nama(teks):
        aman = teks.replace("'", "''")
        model.setFilter(f"nama LIKE '%{aman}%'" if aman else "")
        mapper.toFirst()

    def tambah():
        row = model.rowCount()
        model.insertRow(row)
        mapper.setCurrentIndex(row)

    def simpan():
        row = mapper.currentIndex()
        if row < 0:
            return
        if not input_nama.text().strip() or not input_hp.text().strip():
            QMessageBox.warning(widget, "Peringatan", "Nama dan nomor HP harus diisi.")
            return
        mapper.submit()
        model.select()
        mapper.setCurrentIndex(row)

    input_hp.textChanged.connect(update_operator)
    cari.textChanged.connect(cari_nama)
    mapper.currentIndexChanged.connect(tampilkan_hp)
    mapper.toFirst()

    # ---- tombol navigasi dan aksi ----
    tombol = QHBoxLayout()
    btn_sebelumnya = QPushButton("sebelumnya")
    btn_selanjutnya = QPushButton("selanjutnya")
    btn_tambah = QPushButton("tambah")
    btn_simpan = QPushButton("simpan perubahan")
    btn_sebelumnya.clicked.connect(mapper.toPrevious)
    btn_selanjutnya.clicked.connect(mapper.toNext)
    btn_tambah.clicked.connect(tambah)
    btn_simpan.clicked.connect(simpan)
    tombol.addWidget(btn_sebelumnya)
    tombol.addWidget(btn_selanjutnya)
    tombol.addStretch()
    tombol.addWidget(btn_tambah)
    tombol.addWidget(btn_simpan)
    layout.addLayout(tombol)

    widget.setLayout(layout)

    return widget
