
from PyQt6.QtSql import QSqlQuery, QSqlQueryModel
from PyQt6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QPushButton, QTableView, QLineEdit
)


def halaman_riwayat():
    widget = QWidget()

    search_tanggal = QLineEdit()
    search_tanggal.setPlaceholderText("Cari tanggal...")

    search_status = QLineEdit()
    search_status.setPlaceholderText("Cari status...")

    layout_search = QHBoxLayout()
    layout_search.addWidget(search_tanggal)
    layout_search.addWidget(search_status)

    table = QTableView()
    model = QSqlQueryModel()
    table.setModel(model)

    query = QSqlQuery()
    query.prepare("""
        SELECT id_transaksi, tanggal, id_pelanggan, id_paket,
               metode_bayar, status, total_bayar
        FROM transaksi
        WHERE tanggal LIKE :tanggal
        AND status LIKE :status
        ORDER BY tanggal, id_transaksi
    """)

    def update_query():
        keyword_tanggal = search_tanggal.text()
        keyword_status = search_status.text()

        query.bindValue(":tanggal", f"%{keyword_tanggal}%")
        query.bindValue(":status", f"%{keyword_status}%")

        query.exec()
        model.setQuery(query)


    btn_pelanggan = QPushButton("Daftar Pelanggan")

    def navigasi_pelanggan():
        widget.window().buka_pelanggan()

    btn_pelanggan.clicked.connect(navigasi_pelanggan)


    search_tanggal.textChanged.connect(update_query)
    search_status.textChanged.connect(update_query)


    layout = QVBoxLayout()
    layout.addWidget(QLabel("Halaman Riwayat Transaksi"))
    layout.addLayout(layout_search)
    layout.addWidget(table)
    layout.addWidget(btn_pelanggan)

    widget.setLayout(layout)


    update_query()

    return widget
