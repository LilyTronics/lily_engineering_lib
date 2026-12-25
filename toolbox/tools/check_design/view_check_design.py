"""
View for check design tool.
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItem
from PySide6.QtGui import QStandardItemModel
from PySide6.QtWidgets import QAbstractItemView
from PySide6.QtWidgets import QFileDialog
from PySide6.QtWidgets import QHBoxLayout
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QLineEdit
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QTableView
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget

import toolbox.common.gui.gui_sizes as GuiSizes

from toolbox.common.checkers.design_checker import DesignChecker
from toolbox.common.gui.console_widget import ConsoleWidget
from toolbox.common.gui.dialogs import show_message_box


class ViewCheckDesign(QWidget):

    _HEADERS = [ 'item', 'message' ]

    def __init__(self):
        super().__init__()

        btn_check = QPushButton('Check design')
        btn_check.clicked.connect(self._btn_check_click)
        self._console = ConsoleWidget()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        layout.addWidget(self._create_form())
        layout.addWidget(btn_check, alignment=Qt.AlignLeft)
        layout.addWidget(self._create_table(), stretch=60)
        layout.addWidget(self._console, stretch=30)

    def _create_form(self):
        self._txt_path = QLineEdit()
        self._txt_path.setReadOnly(True)

        btn_browse = QPushButton('Browse...')
        btn_browse.clicked.connect(self._btn_browse_click)

        layout = QHBoxLayout(self)
        layout.addWidget(QLabel('Design file:'))
        layout.addWidget(self._txt_path)
        layout.addWidget(btn_browse)

        widget = QWidget()
        widget.setLayout(layout)
        return widget

    def _create_table(self):
        self._table = QTableView()
        self._table.setEditTriggers(QTableView.NoEditTriggers)
        self._table.verticalHeader().setVisible(False)
        self._table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self._model = QStandardItemModel()
        self._model.setHorizontalHeaderLabels(self._HEADERS)
        self._table.setModel(self._model)
        self._table.resizeColumnsToContents()
        return self._table

    def _btn_browse_click(self):
        filename, _ = QFileDialog.getOpenFileName(
            self, 'Select design', '', 'KiCad design files (*.kicad_pro)'
        )
        if filename:
            self._txt_path.setText(filename)

    def _btn_check_click(self):
        try:
            self._model.removeRows(0, self._model.rowCount())
            design_filename = Path(self._txt_path.text().strip())
            if design_filename.is_file():
                DesignChecker.stdout = self._console.write
                self._console.clear()
                results = DesignChecker.run(design_filename.parent)
                self._console.write(f'\n{len(results)} messages')
                for result in results:
                    row = []
                    for key in self._HEADERS:
                        value = result.get(key, 'undefined')
                        row.append(QStandardItem(str(value)))
                    self._model.appendRow(row)
            self._table.horizontalHeader().setStretchLastSection(False)
            self._table.resizeColumnsToContents()
            for col in range(self._model.columnCount()):
                self._table.setColumnWidth(col, self._table.columnWidth(col) + 15)
            self._table.horizontalHeader().setStretchLastSection(True)
        except Exception as e:
            show_message_box(
                self, 'warning', 'Check design', f'Error checking design:\n{str(e)}'
            )


if __name__ == '__main__':

    from toolbox.tools.test_tool import run_tool

    run_tool(ViewCheckDesign)
