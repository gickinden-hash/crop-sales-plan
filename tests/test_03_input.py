from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database


def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)

    tab = InputTab()
    tab.culture.setCurrentText('Пшеница')
    tab.year.setValue(2024)
    tab.area.setText('100')
    tab.yield_.setText('40')

    tab.on_save()

    records = database.session.query(database.Record).all()
    assert len(records) == 1
    assert records[0].culture == 'Пшеница'
    assert records[0].year == 2024
    assert records[0].volume == 4000.0
    assert records[0].sales == 3630.0