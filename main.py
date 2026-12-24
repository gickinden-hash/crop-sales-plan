import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget
from input_tab import InputTab
from chart_tab import ChartTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Вариант 4: Расчёт плана продажи продукции')
        self.resize(800, 600)
        tabs = QTabWidget()
        tabs.addTab(InputTab(), 'Планирование')
        tabs.addTab(ChartTab(), 'Распределение урожая')
        self.setCentralWidget(tabs)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())