"""
View for Lily ERP tool.
"""

from PySide6.QtCore import Qt
from PySide6.QtCore import QTimer
from PySide6.QtGui import QStandardItem
from PySide6.QtGui import QStandardItemModel
from PySide6.QtWidgets import QAbstractItemView
from PySide6.QtWidgets import QComboBox
from PySide6.QtWidgets import QGridLayout
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QLineEdit
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QTableView
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget

import toolbox.common.gui.gui_sizes as GuiSizes

from toolbox.common.gui.console_widget import ConsoleWidget
from toolbox.common.gui.dialogs import show_message_box
from toolbox.common.models.create_erp_import import create_erp_import_file
from toolbox.common.models.erp_connect import get_components_from_erp
from toolbox.common.models.product_categories import ProductCategories
from toolbox.common.models.update_symbols import update_symbol_property
from toolbox.common.parsers.lib_parser import LibParser


class ViewLilyErp(QWidget):

    _HEADERS = [ 'Lily_ID', 'Name', 'Manufacturer', 'Manufacturer_ID' ]

    def __init__(self):
        super().__init__()

        btn_reload = QPushButton('Reload', parent=self)
        btn_reload.clicked.connect(self._btn_reload_click)
        self._console = ConsoleWidget()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        layout.addWidget(self._create_table(), stretch=60)
        layout.addWidget(btn_reload, alignment=Qt.AlignLeft)
        layout.addWidget(self._create_form(), alignment=Qt.AlignTop | Qt.AlignLeft)
        layout.addWidget(self._console, stretch=30)

        QTimer.singleShot(0, self._init)

    def _create_table(self):
        self._table = QTableView()
        self._table.setEditTriggers(QTableView.NoEditTriggers)
        self._table.verticalHeader().setVisible(False)
        self._table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self._table.clicked.connect(self._table_click)
        self._model = QStandardItemModel()
        self._model.setHorizontalHeaderLabels(self._HEADERS)
        self._table.setModel(self._model)
        self._table.resizeColumnsToContents()
        return self._table

    def _create_form(self):
        self._cmb_categories = QComboBox()
        self._cmb_categories.addItem('')
        self._cmb_categories.addItems(ProductCategories.get_categories())
        self._cmb_categories.textActivated.connect(self._category_selected)

        self._cmb_series = QComboBox()
        self._txt_value = QLineEdit()
        btn_generate = QPushButton('Generate product ID', parent=self)
        btn_generate.clicked.connect(self._btn_generate_click)

        self._txt_low = QLineEdit()
        self._txt_low.setReadOnly(True)
        self._txt_high = QLineEdit()
        self._txt_high.setReadOnly(True)
        self._txt_next = QLineEdit()
        self._txt_next.setReadOnly(True)
        btn_apply_code = QPushButton('Apply to selected part', parent=self)
        btn_apply_code.clicked.connect(self._btn_apply_code_click)

        grid = QGridLayout()
        grid.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        grid.setSpacing(GuiSizes.GRID_SPACING)

        grid.addWidget(QLabel('Category:'), 0, 0)
        grid.addWidget(self._cmb_categories, 0, 1)
        grid.addWidget(QLabel('Series:'), 1, 0)
        grid.addWidget(self._cmb_series, 1, 1)
        grid.addWidget(QLabel('Value:'), 2, 0)
        grid.addWidget(self._txt_value, 2, 1)
        grid.addWidget(btn_generate, 3, 0, 1, 2, alignment=Qt.AlignTop | Qt.AlignLeft)

        grid.addWidget(QLabel('Lowest existing ID:'), 0, 2)
        grid.addWidget(self._txt_low, 0, 3)
        grid.addWidget(QLabel('Highest existing ID:'), 1, 2)
        grid.addWidget(self._txt_high, 1, 3)
        grid.addWidget(QLabel('Next available ID:'), 2, 2)
        grid.addWidget(self._txt_next, 2, 3)
        grid.addWidget(btn_apply_code, 3, 2, 1, 2, alignment=Qt.AlignTop | Qt.AlignLeft)

        widget = QWidget()
        widget.setLayout(grid)
        return widget

    def _init(self):
        LibParser.stdout = self._console.write
        parts = LibParser.get_symbols(True)
        # Sort with NO_ID, first then by Lily_ID
        parts.sort(key=lambda p: (p['Lily_ID'] != 'NO_ID', p['Lily_ID']))
        self._model.removeRows(0, self._model.rowCount())
        for part in parts:
            row = []
            for key in self._HEADERS:
                value = part.get(key, 'undefined')
                row.append(QStandardItem(str(value)))
            self._model.appendRow(row)
        self._table.horizontalHeader().setStretchLastSection(False)
        self._table.resizeColumnsToContents()
        for col in range(self._model.columnCount()):
            self._table.setColumnWidth(col, self._table.columnWidth(col) + 15)
        self._table.horizontalHeader().setStretchLastSection(True)
        self._restore_controls()

    def _restore_controls(self):
        self._cmb_series.setDisabled(True)
        self._txt_value.setDisabled(True)
        self._cmb_series.clear()
        self._txt_value.clear()
        self._txt_low.clear()
        self._txt_high.clear()
        self._txt_next.clear()

    def _enable_controls(self, category):
        self._restore_controls()
        if 'value' in category.product_id:
            self._txt_value.setDisabled(False)
        if len(category.series) > 0:
            self._cmb_series.setDisabled(False)
            self._cmb_series.addItems(category.series)

    def _btn_reload_click(self):
        self._console.clear()
        self._init()

    def _table_click(self, index):
        name = self._model.index(index.row(), 1).data()
        category, series, value = ProductCategories.get_category_for_part(name)
        if category is not None:
            self._restore_controls()
            self._cmb_categories.setCurrentText(category.name)
            self._enable_controls(category)
            self._cmb_series.setCurrentText(series)
            self._txt_value.setText(value)

    def _category_selected(self, text):
        category = ProductCategories.get_category(text)
        if category is not None:
            self._enable_controls(category)

    def _btn_generate_click(self):
        error = ''

        category_in = self._cmb_categories.currentText()
        series = self._cmb_series.currentText()
        value = self._txt_value.text().strip()

        category = ProductCategories.get_category(category_in)
        if category is None:
            error = f"Category '{category_in}' not found."
        else:
            series_number = ''
            if ',' in series:
                series_number = series.split(',')[0]
            id_filter = (
                f'{category.product_id[:category.product_id.index('-') + 1]}{series_number}%'
            )
            result = get_components_from_erp(self._console.write, id_filter)
            if not result[0]:
                error = 'Failed to retrieve components from the ERP database.'
            else:
                product_ids = sorted(list(map(lambda r: r['default_code'], result[1])))
                low = 'na'
                high = 'na'
                if len(product_ids) > 0:
                    low = product_ids[0]
                    high = product_ids[-1]
                next_id = ProductCategories.generate_next_code(category, product_ids, series, value)
                self._txt_low.setText(low)
                self._txt_high.setText(high)
                self._txt_next.setText(next_id)
        if error != '':
            show_message_box(self, 'warning', 'Generate new ID', error)

    def _btn_apply_code_click(self):
        LibParser.stdout = self._console.write
        error = ''
        new_code = self._txt_next.text().strip()
        index = self._table.currentIndex()
        if new_code == '' or not index.isValid():
            if new_code == '':
                error = 'Generate a new ID first'
            elif not index.isValid():
                error = 'No part seleced in the list'
        else:
            selected_part = self._model.index(index.row(), 1).data()
            self._console.write(f"Apply '{new_code}' to '{selected_part}'")
            try:
                matches = [ p for p in LibParser.get_symbols(True) if p['Name'] == selected_part ]
                if len(matches) != 1:
                    raise Exception(f'No matches for part: {selected_part}')
                purchase_info = f'{matches[0]['Manufacturer']} - {matches[0]['Manufacturer_ID']}'
                self._console.write(f"Purchase info: '{purchase_info}'")
                create_erp_import_file(selected_part, new_code, purchase_info, self)
                self._console.write(f"Update library '{selected_part}' with '{new_code}'")
                update_symbol_property(selected_part, 'Lily_ID', new_code)
            except Exception as e:
                error = str(e)
        self._init()
        if error != '':
            show_message_box(self, 'warning', 'Apply new ID', error)



if __name__ == '__main__':

    from toolbox.tools.test_tool import run_tool

    run_tool(ViewLilyErp)
