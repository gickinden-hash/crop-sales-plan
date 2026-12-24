from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QLineEdit, QPushButton, QLabel, QMessageBox, QSpinBox)
from database import session, Record, CULTURES


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        self.culture = QComboBox()
        self.culture.addItems(CULTURES.keys())

        self.year = QSpinBox()
        self.year.setRange(2020, 2030)
        self.year.setValue(2024)

        self.area = QLineEdit()
        self.area.setPlaceholderText('Площадь, га')

        self.yield_ = QLineEdit()
        self.yield_.setPlaceholderText('Урожайность, ц/га')

        row1 = QHBoxLayout()
        row1.addWidget(QLabel('Культура:'));
        row1.addWidget(self.culture)
        row1.addWidget(QLabel('Год:'));
        row1.addWidget(self.year)
        lay.addLayout(row1)

        row2 = QHBoxLayout()
        row2.addWidget(QLabel('Площадь:'));
        row2.addWidget(self.area)
        row2.addWidget(QLabel('Урожайность:'));
        row2.addWidget(self.yield_)
        lay.addLayout(row2)

        self.lbl_vol = QLabel('Объём: —')
        self.lbl_waste = QLabel('Отходы: —')
        self.lbl_rate = QLabel('Норма: —')
        self.lbl_seeds = QLabel('Семена: —')
        self.lbl_sales = QLabel('Реализация: —')

        btn_vol = QPushButton('Объём производства')
        btn_vol.clicked.connect(self.on_volume)

        btn_waste = QPushButton('Зерноотходы')
        btn_waste.clicked.connect(self.on_waste)

        btn_rate = QPushButton('Норма посева')
        btn_rate.clicked.connect(self.on_rate)

        btn_seeds = QPushButton('Объём на семена')
        btn_seeds.clicked.connect(self.on_seeds)

        btn_sales = QPushButton('Реализация')
        btn_sales.clicked.connect(self.on_sales)

        btn_save = QPushButton('Сохранить в БД')
        btn_save.clicked.connect(self.on_save)

        lay.addWidget(btn_vol);
        lay.addWidget(self.lbl_vol)
        lay.addWidget(btn_waste);
        lay.addWidget(self.lbl_waste)
        lay.addWidget(btn_rate);
        lay.addWidget(self.lbl_rate)
        lay.addWidget(btn_seeds);
        lay.addWidget(self.lbl_seeds)
        lay.addWidget(btn_sales);
        lay.addWidget(self.lbl_sales)
        lay.addSpacing(20)
        lay.addWidget(btn_save)

    def on_volume(self):
        try:
            vol = float(self.area.text()) * float(self.yield_.text())
            self.lbl_vol.setText(f'Объём: {vol:.2f} ц')
        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Введите числа в поля Площадь и Урожайность')

    def on_waste(self):
        try:
            vol = float(self.area.text()) * float(self.yield_.text())
            waste = vol * 0.03
            self.lbl_waste.setText(f'Отходы (3%): {waste:.2f} ц')
        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Введите числа в поля Площадь и Урожайность')

    def on_rate(self):
        rate = CULTURES[self.culture.currentText()]
        self.lbl_rate.setText(f'Норма: {rate} ц/га')

    def on_seeds(self):
        try:
            rate = CULTURES[self.culture.currentText()]
            seeds = float(self.area.text()) * rate
            self.lbl_seeds.setText(f'Семена: {seeds:.2f} ц')
        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Введите число в поле Площадь')

    def on_sales(self):
        try:
            area = float(self.area.text())
            yield_ = float(self.yield_.text())
            vol = area * yield_
            waste = vol * 0.03
            seeds = area * CULTURES[self.culture.currentText()]
            sales = vol - waste - seeds
            self.lbl_sales.setText(f'Реализация: {sales:.2f} ц')
        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Заполните Площадь и Урожайность')

    def on_save(self):
        try:
            area = float(self.area.text())
            yield_ = float(self.yield_.text())
            vol = area * yield_
            waste = vol * 0.03
            seeds = area * CULTURES[self.culture.currentText()]
            sales = vol - waste - seeds

            session.add(Record(
                culture=self.culture.currentText(),
                year=self.year.value(),
                area=area,
                yield_=yield_,
                volume=vol,
                waste=waste,
                seeds=seeds,
                sales=sales
            ))
            session.commit()
            QMessageBox.information(self, 'Готово', 'Запись сохранена в БД')

            self.area.clear()
            self.yield_.clear()
            for lbl in (self.lbl_vol, self.lbl_waste, self.lbl_rate, self.lbl_seeds, self.lbl_sales):
                lbl.setText(lbl.text().split(':')[0] + ': —')

        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')