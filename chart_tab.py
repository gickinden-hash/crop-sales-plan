from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton, QLabel
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np
from database import session, Record, CULTURES


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        flt = QHBoxLayout()

        self.f_culture = QComboBox()
        self.f_culture.addItem('Все')
        self.f_culture.addItems(CULTURES.keys())

        self.f_year = QComboBox()
        self._reload_years()

        btn = QPushButton('Гистограмма распределения урожая')
        btn.clicked.connect(self.draw)

        for w in (QLabel('Культура:'), self.f_culture, QLabel('Год:'), self.f_year, btn):
            flt.addWidget(w)
        lay.addLayout(flt)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)

        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def _reload_years(self):
        years = sorted({r.year for r in session.query(Record).all()})
        self.f_year.clear()
        self.f_year.addItem('Все')
        for y in years: self.f_year.addItem(str(y))

    def draw(self):
        self._reload_years()
        q = session.query(Record)
        if self.f_culture.currentText() != 'Все':
            q = q.filter(Record.culture == self.f_culture.currentText())
        if self.f_year.currentText() != 'Все':
            q = q.filter(Record.year == int(self.f_year.currentText()))
        rows = q.order_by(Record.year, Record.culture).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)

        if not rows:
            ax.text(0.5, 0.5, 'Нет данных для отображения', ha='center', va='center')
            self.canvas.draw()
            return

        labels = [f'{r.culture} ({r.year})' for r in rows]
        waste_vals = [r.waste for r in rows]
        seed_vals = [r.seeds for r in rows]
        sales_vals = [r.sales for r in rows]

        y = np.arange(len(labels))
        height = 0.25

        self._bars_waste = ax.barh(y - height, waste_vals, height, label='Отходы', color='#e74c3c')
        self._bars_seeds = ax.barh(y, seed_vals, height, label='Семена', color='#2ecc71')
        self._bars_sales = ax.barh(y + height, sales_vals, height, label='Реализация', color='#3498db')

        ax.set_yticks(y)
        ax.set_yticklabels(labels, fontsize=8)
        ax.set_xlabel('Количество, ц')
        ax.set_title('Распределение урожая')
        ax.legend(loc='lower right')
        ax.grid(axis='x', alpha=0.3)

        self._rows = rows
        self.canvas.draw()

    def on_click(self, event):
        if event.inaxes:
            sets = [
                (self._bars_waste, 'Отходы', 'waste'),
                (self._bars_seeds, 'Семена', 'seeds'),
                (self._bars_sales, 'Реализация', 'sales')
            ]
            for bars, name, attr in sets:
                for bar, row in zip(bars, self._rows):
                    if bar.contains(event)[0]:
                        val = getattr(row, attr)
                        self.window().setWindowTitle(f'{row.culture} {row.year}: {name} = {val:.2f} ц')
                        return

    def on_move(self, event):
        if event.inaxes:
            over = False
            for bars in [self._bars_waste, self._bars_seeds, self._bars_sales]:
                if any(bar.contains(event)[0] for bar in bars):
                    over = True
                    break
            self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)