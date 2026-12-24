from input_tab import InputTab


def test_calc_shows_result_in_label():
    tab = InputTab()
    tab.area.setText('10')
    tab.yield_.setText('10')

    tab.on_volume()
    assert '100.00' in tab.lbl_vol.text()

    tab.on_waste()
    assert '3.00' in tab.lbl_waste.text()