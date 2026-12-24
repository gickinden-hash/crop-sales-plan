from input_tab import InputTab
from database import CULTURES


def test_volume_formula():
    tab = InputTab()
    tab.area.setText('100')
    tab.yield_.setText('40')

    tab.on_volume()
    assert '4000.00' in tab.lbl_vol.text()


def test_sales_formula():
    tab = InputTab()
    tab.culture.setCurrentText('Пшеница')
    tab.area.setText('100')
    tab.yield_.setText('40')

    tab.on_sales()
    assert '3630.00' in tab.lbl_sales.text()