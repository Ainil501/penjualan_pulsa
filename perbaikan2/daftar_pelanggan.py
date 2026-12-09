
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtSql import QSqlTableModel
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QLineEdit, QPushButton, QMessageBox,
    QDataWidgetMapper
)

PREFIX_OPERATOR = {
    "Telkomsel": ["0811", "0812", "0813", "0821", "0822","0823", "0851", "0852", "0853"],
    "Indosat": ["0814", "0815", "0816", "0855","0856", "0857", "0858"],
    "XL": ["0817", "0818", "0819", "0859", "0877", "0878"],
    "AXIS": ["0831", "0832", "0837", "0838"],
    "Tri": ["0895", "0896", "0897", "0898", "0899"],
    "Smartfren": ["0881", "0882", "0883", "0884", "0885","0886", "0887", "0888", "0889"]
}


def cari_operator(nomor):
    prefix = nomor[:4]

    for operator, daftar in PREFIX_OPERATOR.items():
        if prefix in daftar:
            return operator

    return ""


def halaman_pelanggan():
    widget = QWidget()
    layout = QVBoxLayout()


    btn_kembali = QPushButton("Kembali")

    def kembali():
        widget.window().buka_riwayat()

    btn_kembali.clicked.connect(kembali)
    layout.addWidget(btn_kembali)

    input_id = QLineEdit()
    input_id.setReadOnly(True)

    input_nama = QLineEdit()

    input_hp = QLineEdit()
    input_hp.setPlaceholderText("NoTlp: 081234567890")
    input_hp.setValidator(
        QRegularExpressionValidator(
            QRegularExpression(r"0[0-9]{0,12}"), widget
        )
    )

    input_operator = QLineEdit()
    input_operator.setReadOnly(True)

    form = QFormLayout()
    form.addRow("ID Pelanggan", input_id)
    form.addRow("Nama", input_nama)
    form.addRow("Nomor HP", input_hp)
    form.addRow("Operator", input_operator)

    layout.addLayout(form)

    model = QSqlTableModel(widget)
    model.setTable("pelanggan")
    model.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
    model.select()

    mapper = QDataWidgetMapper(widget)
    mapper.setModel(model)
    mapper.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)

    mapper.addMapping(input_id, 0)
    mapper.addMapping(input_nama, 1)
    mapper.addMapping(input_hp, 2)

    def update_operator(nomor):
        input_operator.setText(cari_operator(nomor))

    input_hp.textChanged.connect(update_operator)

    def tambah():
        row = model.rowCount()
        model.insertRow(row)
        mapper.setCurrentIndex(row)

        input_id.setText(str(row+1))
        input_nama.clear()
        input_hp.clear()
        input_operator.clear()
        input_nama.setFocus()


    def simpan():
        nama = input_nama.text().strip()
        nomor = input_hp.text().strip()

        if not nama:
            input_nama.setText('Anonim')
        if not nomor:
            input_hp.setText('0000')

        
        row = mapper.currentIndex()

        mapper.submit()

        if model.submitAll():
            model.select()
            mapper.setCurrentIndex(min(row, model.rowCount() - 1))
            print("Data berhasil disimpan")
        else:
            print("Gagal:", model.lastError().text())

    tombol = QHBoxLayout()

    btn_sebelumnya = QPushButton("Sebelumnya")
    btn_selanjutnya = QPushButton("Selanjutnya")
    btn_tambah = QPushButton("Tambah")
    btn_simpan = QPushButton("Simpan Perubahan")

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

    mapper.toFirst()

    return widget
