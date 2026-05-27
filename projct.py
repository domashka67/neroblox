import sys
import pyodbc
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QMessageBox, QStackedWidget, QTableWidget,
    QTableWidgetItem, QComboBox, QHeaderView,
    QFormLayout, QSpinBox, QFrame, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QRect
from PySide6.QtGui import QColor, QFont, QPalette, QIcon, QPixmap


# тут храним настройки подключения к базе данных и список пользователей
DB_CONFIG = (
                     "DRIVER={ODBC Driver 17 for SQL Server};"
                     "SERVER=ms-sql-9.in-solve.ru;"
                     "DATABASE=1gb_5train3;"
                     "UID=1gb_mari2025;"
                     "PWD=Student2023@_;"
)

USERS = {
    "admin": {"password": "admin", "full_name": "Иванов Иван Иванович"}
}


def get_connection():
    return pyodbc.connect(DB_CONFIG)



APP_STYLE = """
    QMainWindow, QWidget {
        background-color: #FFFFFF;
        color: #1a1a2e;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
        font-size: 13px;
    }

    /* Основная кнопка — акцентный цвет */
    QPushButton {
        background-color: #0C4882;
        color: #FFFFFF;
        border: none;
        border-radius: 6px;
        padding: 8px 18px;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
        font-weight: 600;
        font-size: 13px;
        min-height: 36px;
    }
    QPushButton:hover {
        background-color: #0e5aa0;
    }
    QPushButton:pressed {
        background-color: #093a6b;
    }

    /* Вторичная кнопка */
    QPushButton[secondary="true"] {
        background-color: #BBDCFA;
        color: #0C4882;
        border: 1px solid #0C4882;
    }
    QPushButton[secondary="true"]:hover {
        background-color: #a3cef7;
        color: #093a6b;
    }

    /* Кнопка удаления */
    QPushButton[danger="true"] {
        background-color: #fce8e8;
        color: #b91c1c;
        border: 1px solid #f87171;
    }
    QPushButton[danger="true"]:hover {
        background-color: #fbd5d5;
        color: #991b1b;
        border-color: #ef4444;
    }

    /* Кнопка вкладки */
    QPushButton[tab="true"] {
        background-color: #BBDCFA;
        color: #0C4882;
        border: none;
        border-radius: 6px;
        padding: 8px 20px;
        font-weight: 500;
    }
    QPushButton[tab="true"]:hover {
        background-color: #a3cef7;
    }
    QPushButton[tab="true"][active="true"] {
        background-color: #0C4882;
        color: #FFFFFF;
    }

    /* Поля ввода */
    QLineEdit {
        background-color: #FFFFFF;
        border: 1.5px solid #BBDCFA;
        border-radius: 6px;
        padding: 8px 12px;
        color: #1a1a2e;
        font-size: 13px;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
        selection-background-color: #0C4882;
        selection-color: #FFFFFF;
    }
    QLineEdit:focus {
        border-color: #0C4882;
        background-color: #f5faff;
    }
    QLineEdit::placeholder {
        color: #90aac8;
    }

    /* Выпадающие списки */
    QComboBox {
        background-color: #FFFFFF;
        border: 1.5px solid #BBDCFA;
        border-radius: 6px;
        padding: 8px 12px;
        color: #1a1a2e;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
        min-height: 36px;
    }
    QComboBox:focus {
        border-color: #0C4882;
    }
    QComboBox::drop-down {
        border: none;
        width: 30px;
    }
    QComboBox::down-arrow {
        image: none;
        border-left: 5px solid transparent;
        border-right: 5px solid transparent;
        border-top: 6px solid #0C4882;
        width: 0;
        height: 0;
        margin-right: 8px;
    }
    QComboBox QAbstractItemView {
        background-color: #FFFFFF;
        border: 1px solid #BBDCFA;
        border-radius: 6px;
        color: #1a1a2e;
        selection-background-color: #0C4882;
        selection-color: #FFFFFF;
        padding: 4px;
    }

    /* SpinBox */
    QSpinBox {
        background-color: #FFFFFF;
        border: 1.5px solid #BBDCFA;
        border-radius: 6px;
        padding: 8px 12px;
        color: #1a1a2e;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
        min-height: 36px;
    }
    QSpinBox:focus {
        border-color: #0C4882;
    }
    QSpinBox::up-button, QSpinBox::down-button {
        background-color: #BBDCFA;
        border: none;
        width: 20px;
    }
    QSpinBox::up-button:hover, QSpinBox::down-button:hover {
        background-color: #0C4882;
    }

    /* Таблица */
    QTableWidget {
        background-color: #FFFFFF;
        border: 1px solid #BBDCFA;
        border-radius: 8px;
        gridline-color: #BBDCFA;
        color: #1a1a2e;
        font-size: 13px;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
    }
    QTableWidget::item {
        padding: 10px 12px;
        border-bottom: 1px solid #e8f3fd;
    }
    QTableWidget::item:selected {
        background-color: #BBDCFA;
        color: #0C4882;
    }
    QTableWidget::item:hover {
        background-color: #e8f3fd;
    }
    QHeaderView::section {
        background-color: #0C4882;
        color: #FFFFFF;
        font-weight: 700;
        font-size: 12px;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
        letter-spacing: 0.5px;
        padding: 12px;
        border: none;
        border-bottom: 2px solid #093a6b;
    }

    /* Лейблы */
    QLabel {
        color: #3a5068;
        font-size: 13px;
        font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
    }
    QLabel[title="true"] {
        color: #0C4882;
        font-size: 22px;
        font-weight: 700;
    }
    QLabel[subtitle="true"] {
        color: #7a9ab8;
        font-size: 12px;
    }
    QLabel[user="true"] {
        color: #0C4882;
        font-weight: 600;
        font-size: 13px;
    }

    /* Скроллбар */
    QScrollBar:vertical {
        background-color: #e8f3fd;
        width: 8px;
        border-radius: 4px;
    }
    QScrollBar::handle:vertical {
        background-color: #BBDCFA;
        border-radius: 4px;
        min-height: 30px;
    }
    QScrollBar::handle:vertical:hover {
        background-color: #0C4882;
    }
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0;
    }

    /* Разделитель */
    QFrame[separator="true"] {
        background-color: #BBDCFA;
        max-height: 1px;
    }
"""


def make_btn(text, secondary=False, danger=False, tab=False):
    """Создаёт стилизованную кнопку с нужным типом."""
    btn = QPushButton(text)
    if secondary:
        btn.setProperty("secondary", "true")
    if danger:
        btn.setProperty("danger", "true")
    if tab:
        btn.setProperty("tab", "true")
    btn.style().unpolish(btn)
    btn.style().polish(btn)
    return btn


def make_label(text, title=False, subtitle=False, user=False):
    """Создаёт стилизованный лейбл."""
    lbl = QLabel(text)
    if title:
        lbl.setProperty("title", "true")
    if subtitle:
        lbl.setProperty("subtitle", "true")
    if user:
        lbl.setProperty("user", "true")
    return lbl


def add_shadow(widget, color="#0C4882", blur=20, opacity=60):
    """Добавляет тень виджету."""
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(blur)
    shadow.setColor(QColor(color))
    shadow.setOffset(0, 3)
    widget.setGraphicsEffect(shadow)



# partner_id передаётся если редактируем, иначе None
class PartnerFormPage(QWidget):
    def __init__(self, main_window, partner_id=None):
        super().__init__()
        self.main_window = main_window
        self.partner_id = partner_id

        outer = QVBoxLayout()
        outer.setContentsMargins(40, 30, 40, 30)
        outer.setSpacing(20)

        # сверху показываем название формы и кнопку назад чтобы вернуться
        header = QHBoxLayout()
        title_text = "✏️  Редактирование партнёра" if partner_id else "➕  Добавление партнёра"
        title = make_label(title_text, title=True)
        btn_back = make_btn("← Назад", secondary=True)
        btn_back.setFixedWidth(110)
        btn_back.clicked.connect(self.go_back)
        header.addWidget(title)
        header.addStretch()
        header.addWidget(btn_back)

        # делаем красивую карточку с рамкой чтобы поля не висели просто так
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 10px;
                border: 1.5px solid #BBDCFA;
            }
        """)
        add_shadow(card, "#0C4882", blur=20, opacity=40)

        form_layout = QFormLayout()
        form_layout.setContentsMargins(30, 25, 30, 25)
        form_layout.setSpacing(14)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        def field_label(text):
            lbl = QLabel(text)
            lbl.setStyleSheet(
                "color: #0C4882; font-size: 11px; font-weight: 700; letter-spacing: 0.8px;"
                "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
            )
            return lbl

        self.type_combo = QComboBox()
        self.partner_types = []
        self.load_partner_types()
        form_layout.addRow(field_label("ТИП ПАРТНЁРА *"), self.type_combo)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Введите наименование партнёра")
        form_layout.addRow(field_label("НАИМЕНОВАНИЕ *"), self.name_input)

        self.director_input = QLineEdit()
        self.director_input.setPlaceholderText("Фамилия Имя Отчество")
        form_layout.addRow(field_label("ФИО ДИРЕКТОРА *"), self.director_input)

        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Введите юридический адрес")
        form_layout.addRow(field_label("АДРЕС *"), self.address_input)

        self.rating_input = QSpinBox()
        self.rating_input.setMinimum(0)
        self.rating_input.setMaximum(999999)
        form_layout.addRow(field_label("РЕЙТИНГ *"), self.rating_input)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("+7 (999) 999-99-99")
        form_layout.addRow(field_label("ТЕЛЕФОН *"), self.phone_input)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("example@company.ru")
        form_layout.addRow(field_label("EMAIL *"), self.email_input)

        card.setLayout(form_layout)

        # кнопка сохранить, выравниваем вправо
        btn_row = QHBoxLayout()
        btn_save = make_btn("💾  Сохранить")
        btn_save.setFixedWidth(160)
        btn_save.clicked.connect(self.save_partner)
        add_shadow(btn_save, "#0C4882", blur=12)

        btn_row.addStretch()
        btn_row.addWidget(btn_save)

        outer.addLayout(header)
        outer.addWidget(card)
        outer.addLayout(btn_row)
        outer.addStretch()

        self.setLayout(outer)

        if self.partner_id:
            self.load_partner_data()

    def load_partner_types(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT PartnerTypeID, PartnerTypeName FROM dbo.PartnerType")
            self.partner_types = cursor.fetchall()
            conn.close()
            for pt in self.partner_types:
                self.type_combo.addItem(pt[1], pt[0])
        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось загрузить типы партнёров:\n{e}")

    def load_partner_data(self):
        """Подгружает данные партнёра в поля формы при редактировании."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT PartnerTypeID, PartnerName, DirectorName, "
                "LegalAddress, Rating, Phone, Email "
                "FROM dbo.Partner WHERE PartnerID = ?",
                self.partner_id
            )
            row = cursor.fetchone()
            conn.close()

            if not row:
                QMessageBox.warning(self, "Предупреждение",
                    "Партнёр не найден в базе данных.")
                self.go_back()
                return

            type_index = self.type_combo.findData(row[0])
            if type_index >= 0:
                self.type_combo.setCurrentIndex(type_index)

            self.name_input.setText(str(row[1]) if row[1] else "")
            self.director_input.setText(str(row[2]) if row[2] else "")
            self.address_input.setText(str(row[3]) if row[3] else "")
            self.rating_input.setValue(int(row[4]) if row[4] else 0)
            self.phone_input.setText(str(row[5]) if row[5] else "")
            self.email_input.setText(str(row[6]) if row[6] else "")

        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось загрузить данные партнёра:\n{e}")

    def validate_fields(self):
        """Проверяет обязательные поля. Возвращает список ошибок."""
        errors = []
        if not self.name_input.text().strip():
            errors.append("• Наименование партнёра не может быть пустым.")
        if not self.director_input.text().strip():
            errors.append("• ФИО директора не может быть пустым.")
        if not self.address_input.text().strip():
            errors.append("• Адрес не может быть пустым.")
        if not self.phone_input.text().strip():
            errors.append("• Телефон не может быть пустым.")
        if not self.email_input.text().strip():
            errors.append("• Email не может быть пустым.")
        elif "@" not in self.email_input.text():
            errors.append("• Email введён некорректно — должен содержать символ @.")
        return errors

    def save_partner(self):
        errors = self.validate_fields()
        if errors:
            QMessageBox.warning(self, "Ошибка ввода",
                "Пожалуйста, исправьте следующие ошибки:\n\n" + "\n".join(errors))
            return

        partner_type_id = self.type_combo.currentData()
        name = self.name_input.text().strip()
        director = self.director_input.text().strip()
        address = self.address_input.text().strip()
        rating = self.rating_input.value()
        phone = self.phone_input.text().strip()
        email = self.email_input.text().strip()

        try:
            conn = get_connection()
            cursor = conn.cursor()

            if self.partner_id:
                cursor.execute(
                    "UPDATE dbo.Partner SET PartnerTypeID=?, PartnerName=?, "
                    "DirectorName=?, LegalAddress=?, Rating=?, Phone=?, Email=? "
                    "WHERE PartnerID=?",
                    partner_type_id, name, director, address,
                    rating, phone, email, self.partner_id
                )
                msg = "Данные партнёра успешно обновлены."
            else:
                cursor.execute(
                    "INSERT INTO dbo.Partner "
                    "(PartnerTypeID, PartnerName, DirectorName, LegalAddress, Rating, Phone, Email) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?)",
                    partner_type_id, name, director, address, rating, phone, email
                )
                msg = "Партнёр успешно добавлен."

            conn.commit()
            conn.close()

            QMessageBox.information(self, "Успешно", msg)
            self.main_window.go_to_dashboard_partners()

        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось сохранить данные:\n{e}")

    def go_back(self):
        self.main_window.go_to_dashboard_partners()


# страница со списком всех партнёров, можно искать и удалять
class PartnerListPage(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.all_rows = []

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(16)

        # вверху название страницы и кнопки добавить/удалить
        header = QHBoxLayout()
        title = make_label("🤝  Партнёры", title=True)
        btn_add = make_btn("➕  Добавить")
        btn_add.setFixedWidth(140)
        btn_add.clicked.connect(self.main_window.go_to_partner_add)
        add_shadow(btn_add, "#0C4882", blur=12)

        self.btn_delete = make_btn("🗑  Удалить", danger=True)
        self.btn_delete.setFixedWidth(130)
        self.btn_delete.clicked.connect(self.delete_partner)

        header.addWidget(title)
        header.addStretch()
        header.addWidget(btn_add)
        header.addWidget(self.btn_delete)

        # строка поиска, фильтрует таблицу по мере ввода
        search_row = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "🔍  Поиск по наименованию, директору, адресу, телефону, email...")
        self.search_input.textChanged.connect(self.apply_filters)
        search_row.addWidget(self.search_input)

        hint = make_label("Нажмите на строку для редактирования", subtitle=True)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "Наименование", "Тип", "Директор", "Телефон", "Email", "Рейтинг"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(False)
        self.table.verticalHeader().setVisible(False)
        self.table.cellClicked.connect(self.on_row_clicked)

        layout.addLayout(header)
        layout.addLayout(search_row)
        layout.addWidget(hint)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_partners(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT
                    p.PartnerID,
                    p.PartnerName,
                    pt.PartnerTypeName,
                    p.DirectorName,
                    p.Phone,
                    p.Email,
                    p.Rating
                FROM dbo.Partner p
                LEFT JOIN dbo.PartnerType pt
                    ON p.PartnerTypeID = pt.PartnerTypeID
            """)
            self.all_rows = cursor.fetchall()
            conn.close()
            self.apply_filters()
        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось загрузить список партнёров:\n{e}")

    def apply_filters(self):
        search_text = self.search_input.text().strip().lower()

        filtered = []
        for row in self.all_rows:
            searchable = " ".join([
                str(row[1]) if row[1] else "",
                str(row[2]) if row[2] else "",
                str(row[3]) if row[3] else "",
                str(row[4]) if row[4] else "",
                str(row[5]) if row[5] else "",
            ]).lower()

            if search_text and search_text not in searchable:
                continue
            filtered.append(row)

        self.table.setRowCount(len(filtered))
        for row_idx, row in enumerate(filtered):
            item = QTableWidgetItem(str(row[1]) if row[1] else "")
            item.setData(Qt.ItemDataRole.UserRole, row[0])
            self.table.setItem(row_idx, 0, item)
            self.table.setItem(row_idx, 1, QTableWidgetItem(str(row[2]) if row[2] else ""))
            self.table.setItem(row_idx, 2, QTableWidgetItem(str(row[3]) if row[3] else ""))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(row[4]) if row[4] else ""))
            self.table.setItem(row_idx, 4, QTableWidgetItem(str(row[5]) if row[5] else ""))
            self.table.setItem(row_idx, 5, QTableWidgetItem(str(row[6]) if row[6] else ""))

    def on_row_clicked(self, row, col):
        item = self.table.item(row, 0)
        if item:
            partner_id = item.data(Qt.ItemDataRole.UserRole)
            self.main_window.go_to_partner_edit(partner_id)

    def delete_partner(self):
        """Удаляет выбранного партнёра с подтверждением."""
        selected_rows = self.table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, "Ничего не выбрано",
                "Пожалуйста, выберите партнёра в таблице для удаления.")
            return

        row = self.table.currentRow()
        item = self.table.item(row, 0)
        partner_id = item.data(Qt.ItemDataRole.UserRole)
        partner_name = item.text()

        reply = QMessageBox.warning(
            self, "Подтверждение удаления",
            f"Вы действительно хотите удалить партнёра «{partner_name}»?\n\n"
            "Это действие необратимо. Все связанные заявки также будут удалены.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply != QMessageBox.StandardButton.Yes:
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM dbo.PartnerProductRequest WHERE PartnerID = ?",
                partner_id
            )
            cursor.execute(
                "DELETE FROM dbo.Partner WHERE PartnerID = ?",
                partner_id
            )
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Успешно",
                f"Партнёр «{partner_name}» успешно удалён.")
            self.load_partners()

        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось удалить партнёра:\n{e}")


# страница с продукцией, тут только просмотр без редактирования
class ProductPage(QWidget):
    def __init__(self):
        super().__init__()
        self.all_rows = []

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(16)

        title = make_label("📦  Продукция", title=True)

        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "🔍  Поиск по названию, артикулу, типу материала, типу продукции...")
        self.search_input.textChanged.connect(self.apply_filters)

        self.type_combo = QComboBox()
        self.type_combo.setFixedWidth(200)
        self.type_combo.addItem("Все типы продукции")
        self.type_combo.currentIndexChanged.connect(self.apply_filters)
        self.load_product_types()

        self.sort_combo = QComboBox()
        self.sort_combo.setFixedWidth(180)
        self.sort_combo.addItems([
            "↕  Без сортировки",
            "↑  Цена (возр.)",
            "↓  Цена (убыв.)"
        ])
        self.sort_combo.currentIndexChanged.connect(self.apply_filters)

        filter_layout.addWidget(self.search_input)
        filter_layout.addWidget(self.type_combo)
        filter_layout.addWidget(self.sort_combo)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Название", "Тип продукции", "Артикул", "Тип материала", "Мин. цена (руб.)"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.verticalHeader().setVisible(False)

        layout.addWidget(title)
        layout.addLayout(filter_layout)
        layout.addWidget(self.table)

        self.setLayout(layout)
        self.load_products()

    def load_product_types(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT ProductTypeName FROM dbo.ProductType ORDER BY ProductTypeName")
            types = cursor.fetchall()
            conn.close()
            for t in types:
                self.type_combo.addItem(str(t[0]))
        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось загрузить типы продукции:\n{e}")

    def load_products(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT
                    p.ProductName,
                    pt.ProductTypeName,
                    p.ArticleNumber,
                    mt.MaterialTypeName,
                    p.MinPartnerCost
                FROM dbo.Product p
                LEFT JOIN dbo.ProductType pt ON p.ProductTypeID = pt.ProductTypeID
                LEFT JOIN dbo.MaterialType mt ON p.MaterialTypeID = mt.MaterialTypeID
            """)
            self.all_rows = cursor.fetchall()
            conn.close()
            self.apply_filters()
        except pyodbc.Error as e:
            QMessageBox.critical(self, "Ошибка БД",
                f"Не удалось загрузить список продукции:\n{e}")

    def apply_filters(self):
        """Поиск, фильтрация и сортировка применяются совместно в реальном времени."""
        search_text = self.search_input.text().strip().lower()
        selected_type = self.type_combo.currentText()
        sort_index = self.sort_combo.currentIndex()

        filtered = []
        for row in self.all_rows:
            searchable = " ".join([
                str(row[0]) if row[0] else "",
                str(row[1]) if row[1] else "",
                str(row[2]) if row[2] else "",
                str(row[3]) if row[3] else "",
            ]).lower()

            if search_text and search_text not in searchable:
                continue
            if selected_type != "Все типы продукции" and str(row[1]) != selected_type:
                continue

            filtered.append(row)

        if sort_index == 1:
            filtered.sort(key=lambda r: float(r[4]) if r[4] else 0)
        elif sort_index == 2:
            filtered.sort(key=lambda r: float(r[4]) if r[4] else 0, reverse=True)

        self.table.setRowCount(len(filtered))
        for row_idx, row in enumerate(filtered):
            for col_idx, value in enumerate(row):
                if col_idx == 4 and value is not None:
                    cost = max(0.0, float(value))
                    text = f"{cost:.2f}"
                else:
                    text = str(value) if value is not None else ""
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(text))


# форма входа в систему, показывается когда нажимают кнопку авторизации
class LoginPage(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window


        self.setStyleSheet("background-color: #BBDCFA;")

        outer = QVBoxLayout()
        outer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = QFrame()
        card.setFixedWidth(420)
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1.5px solid #BBDCFA;
            }
        """)
        add_shadow(card, "#0C4882", blur=30, opacity=60)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(16)


        logo = QLabel()
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        _pixmap = QPixmap("Новые технологии.png")
        if not _pixmap.isNull():
            _scaled = _pixmap.scaled(
                200, 80,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            logo.setPixmap(_scaled)
        logo.setStyleSheet("background: transparent;")

        title = make_label("Добро пожаловать", title=True)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "color: #0C4882; font-size: 22px; font-weight: 700; background: transparent;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )

        subtitle = make_label("Войдите в систему управления партнёрами", subtitle=True)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet(
            "color: #5a7a98; font-size: 12px; background: transparent;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )

        sep = QFrame()
        sep.setProperty("separator", "true")
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("background-color: #BBDCFA; margin: 4px 0; max-height: 1px;")

        lbl_login = QLabel("ЛОГИН")
        lbl_login.setStyleSheet(
            "color: #0C4882; font-size: 11px; font-weight: 700; letter-spacing: 1px; background: transparent;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )
        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText("Введите логин")

        lbl_pass = QLabel("ПАРОЛЬ")
        lbl_pass.setStyleSheet(
            "color: #0C4882; font-size: 11px; font-weight: 700; letter-spacing: 1px; background: transparent;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Введите пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        btn_login = make_btn("🔐  Войти в систему")
        btn_login.setMinimumHeight(44)
        btn_login.clicked.connect(self.check_credentials)
        add_shadow(btn_login, "#0C4882", blur=16)

        btn_back = make_btn("← Назад", secondary=True)
        btn_back.setMinimumHeight(38)
        btn_back.clicked.connect(self.main_window.go_to_main)

        card_layout.addWidget(logo)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addWidget(sep)
        card_layout.addSpacing(8)
        card_layout.addWidget(lbl_login)
        card_layout.addWidget(self.login_input)
        card_layout.addWidget(lbl_pass)
        card_layout.addWidget(self.password_input)
        card_layout.addSpacing(8)
        card_layout.addWidget(btn_login)
        card_layout.addWidget(btn_back)

        card.setLayout(card_layout)
        outer.addWidget(card)
        self.setLayout(outer)

    def check_credentials(self):
        login = self.login_input.text().strip()
        password = self.password_input.text().strip()
        user = USERS.get(login)

        if user and user["password"] == password:
            self.login_input.clear()
            self.password_input.clear()
            self.main_window.go_to_dashboard(user["full_name"])
        else:
            QMessageBox.warning(self, "Ошибка авторизации",
                "Неверный логин или пароль.\n"
                "Проверьте введённые данные и попробуйте снова.")


# главная страница для незарегистрированного пользователя
# видит только продукцию, без партнёров
class MainPage(QWidget):
    def __init__(self, main_window):
        super().__init__()

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)


        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background-color: #0C4882;
                border-bottom: none;
            }
        """)
        header.setFixedHeight(60)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(24, 0, 24, 0)

        _logo_pix = QPixmap("Новые технологии.png")
        header_logo = QLabel()
        header_logo.setStyleSheet("background: transparent;")
        if not _logo_pix.isNull():
            header_logo.setPixmap(_logo_pix.scaled(
                36, 36,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            ))

        app_title = QLabel("  Система управления партнёрами")
        app_title.setStyleSheet(
            "color: #FFFFFF; font-weight: 700; font-size: 15px; background: transparent;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )

        guest_badge = QLabel("👤  Гость")
        guest_badge.setStyleSheet(
            "color: #BBDCFA; background-color: rgba(255,255,255,0.15); border-radius: 12px;"
            "padding: 4px 12px; font-size: 12px;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )

        btn_login = QPushButton("🔐  Авторизация")
        btn_login.setFixedWidth(150)
        btn_login.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF;
                color: #0C4882;
                border: none;
                border-radius: 6px;
                padding: 8px 18px;
                font-weight: 700;
                font-size: 13px;
                min-height: 36px;
                font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
            }
            QPushButton:hover {
                background-color: #BBDCFA;
            }
        """)
        btn_login.clicked.connect(main_window.go_to_login)

        header_layout.addWidget(header_logo)
        header_layout.addWidget(app_title)
        header_layout.addStretch()
        header_layout.addWidget(guest_badge)
        header_layout.addSpacing(10)
        header_layout.addWidget(btn_login)

        self.product_page = ProductPage()

        layout.addWidget(header)
        layout.addWidget(self.product_page)

        self.setLayout(layout)


# страница после успешного входа, тут уже видны все вкладки
class DashboardPage(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background-color: #0C4882;
                border-bottom: none;
            }
        """)
        header.setFixedHeight(60)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(24, 0, 24, 0)


        _logo_pix2 = QPixmap("Новые технологии.png")
        header_logo2 = QLabel()
        header_logo2.setStyleSheet("background: transparent;")
        if not _logo_pix2.isNull():
            header_logo2.setPixmap(_logo_pix2.scaled(
                36, 36,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            ))

        app_title = QLabel("  Система управления партнёрами")
        app_title.setStyleSheet(
            "color: #FFFFFF; font-weight: 700; font-size: 15px; background: transparent;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )

        self.user_label = QLabel("")
        self.user_label.setStyleSheet(
            "color: #0C4882; background-color: #BBDCFA; border-radius: 12px;"
            "padding: 4px 14px; font-weight: 600; font-size: 12px;"
            "font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;"
        )

        btn_logout = QPushButton("🚪  Выйти")
        btn_logout.setFixedWidth(110)
        btn_logout.setStyleSheet("""
            QPushButton {
                background-color: rgba(255,255,255,0.15);
                color: #FFFFFF;
                border: 1px solid rgba(255,255,255,0.4);
                border-radius: 6px;
                padding: 8px 18px;
                font-size: 13px;
                min-height: 36px;
                font-family: 'Bahnschrift Light SemiCondensed', 'Bahnschrift', 'Segoe UI', sans-serif;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.25);
            }
        """)
        btn_logout.clicked.connect(main_window.go_to_main)

        header_layout.addWidget(header_logo2)
        header_layout.addWidget(app_title)
        header_layout.addStretch()
        header_layout.addWidget(self.user_label)
        header_layout.addSpacing(10)
        header_layout.addWidget(btn_logout)

        nav = QFrame()
        nav.setStyleSheet("QFrame { background-color: #BBDCFA; border-bottom: 2px solid #0C4882; }")
        nav.setFixedHeight(50)
        nav_layout = QHBoxLayout(nav)
        nav_layout.setContentsMargins(24, 0, 24, 0)
        nav_layout.setSpacing(8)

        self.btn_tab_products = make_btn("📦  Продукция", tab=True)
        self.btn_tab_products.setProperty("active", "true")
        self.btn_tab_products.clicked.connect(lambda: self.show_tab(0))

        self.btn_tab_partners = make_btn("🤝  Партнёры", tab=True)
        self.btn_tab_partners.clicked.connect(lambda: self.show_tab(1))

        nav_layout.addWidget(self.btn_tab_products)
        nav_layout.addWidget(self.btn_tab_partners)
        nav_layout.addStretch()

        # основная область, переключается между вкладками
        self.content_stack = QStackedWidget()
        self.product_page = ProductPage()
        self.partner_list_page = PartnerListPage(main_window)

        self.content_stack.addWidget(self.product_page)
        self.content_stack.addWidget(self.partner_list_page)

        layout.addWidget(header)
        layout.addWidget(nav)
        layout.addWidget(self.content_stack)

        self.setLayout(layout)

    def show_tab(self, index):
        self.content_stack.setCurrentIndex(index)
        self.btn_tab_products.setProperty("active", "true" if index == 0 else "false")
        self.btn_tab_partners.setProperty("active", "true" if index == 1 else "false")
        self.btn_tab_products.style().unpolish(self.btn_tab_products)
        self.btn_tab_products.style().polish(self.btn_tab_products)
        self.btn_tab_partners.style().unpolish(self.btn_tab_partners)
        self.btn_tab_partners.style().polish(self.btn_tab_partners)

    def set_user(self, full_name):
        self.user_label.setText(f"👤  {full_name}")
        self.product_page.load_products()
        self.partner_list_page.load_partners()

    def refresh_partners(self):
        self.partner_list_page.load_partners()
        self.show_tab(1)


# главное окно приложения, управляет переходами между страницами
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(1200, 700)

        self.setWindowIcon(QIcon("Новые технологии.ico"))

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.main_page = MainPage(self)
        self.login_page = LoginPage(self)
        self.dashboard_page = DashboardPage(self)

        self.stack.addWidget(self.main_page)
        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.dashboard_page)

        self.go_to_main()

    def go_to_main(self):
        self.setWindowTitle("Система управления партнёрами")
        self.stack.setCurrentIndex(0)

    def go_to_login(self):
        self.setWindowTitle("Авторизация")
        self.stack.setCurrentIndex(1)

    def go_to_dashboard(self, full_name):
        self.setWindowTitle("Личный кабинет")
        self.dashboard_page.set_user(full_name)
        self.stack.setCurrentIndex(2)

    def go_to_dashboard_partners(self):
        """Возврат на дашборд с обновлением списка партнёров."""
        self.setWindowTitle("Личный кабинет")
        self.dashboard_page.refresh_partners()
        self.stack.setCurrentIndex(2)

    def go_to_partner_add(self):
        self.setWindowTitle("Добавление партнёра")
        self._open_partner_form(partner_id=None)

    def go_to_partner_edit(self, partner_id):
        self.setWindowTitle("Редактирование партнёра")
        self._open_partner_form(partner_id=partner_id)

    def _open_partner_form(self, partner_id):
        """Динамически создаёт форму партнёра и показывает её."""
        if self.stack.count() > 3:
            old = self.stack.widget(3)
            self.stack.removeWidget(old)
            old.deleteLater()

        form = PartnerFormPage(self, partner_id=partner_id)
        self.stack.addWidget(form)
        self.stack.setCurrentIndex(3)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_STYLE)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())