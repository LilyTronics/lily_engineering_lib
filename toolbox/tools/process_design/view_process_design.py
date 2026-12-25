"""
View for process design tool.
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFileDialog
from PySide6.QtWidgets import QHBoxLayout
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QLineEdit
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget

import toolbox.common.gui.gui_sizes as GuiSizes

from toolbox.common.gui.check_list_box import CheckListBox
from toolbox.common.gui.console_widget import ConsoleWidget
from toolbox.common.gui.dialogs import show_message_box
from toolbox.tools.process_design.process_design import process_design
from toolbox.tools.process_design.process_options import ProcessOptions


class ViewProcessDesign(QWidget):

    _LIST_WIDTH = 200
    _LIST_HEIGHT = 230

    def __init__(self):
        super().__init__()

        btn_process = QPushButton('Process design')
        btn_process.clicked.connect(self._btn_process_click)
        self._console = ConsoleWidget()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        layout.addWidget(self._create_select_design())
        layout.addWidget(self._create_form(), alignment=Qt.AlignTop | Qt.AlignLeft)
        layout.addWidget(btn_process, alignment=Qt.AlignLeft)
        layout.addWidget(self._console)

    def _create_select_design(self):
        self._txt_path = QLineEdit()
        self._txt_path.setReadOnly(True)

        btn_browse = QPushButton('Browse...')
        btn_browse.clicked.connect(self._btn_browse_click)

        layout = QHBoxLayout()
        layout.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        layout.addWidget(QLabel('Design file:'))
        layout.addWidget(self._txt_path)
        layout.addWidget(btn_browse)

        widget = QWidget()
        widget.setLayout(layout)
        return widget

    def _create_form(self):
        self._lst_outputs = CheckListBox()
        self._lst_outputs.setFixedWidth(self._LIST_WIDTH)
        self._lst_outputs.setFixedHeight(self._LIST_HEIGHT)
        self._lst_outputs.add_list_items(ProcessOptions.OUTPUT_OPTIONS)
        self._lst_outputs.set_checked_strings(ProcessOptions.OUTPUT_OPTIONS)

        self._lst_bom = CheckListBox()
        self._lst_bom.setFixedWidth(self._LIST_WIDTH)
        self._lst_bom.setFixedHeight(self._LIST_HEIGHT)
        self._lst_bom.add_list_items(ProcessOptions.BOM_OPTIONS)
        self._lst_bom.set_checked_strings(ProcessOptions.BOM_OPTIONS)

        layout = QHBoxLayout()
        layout.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        layout.addWidget(QLabel('Outputs:'), alignment=Qt.AlignTop | Qt.AlignLeft)
        layout.addWidget(self._lst_outputs)
        layout.addWidget(QLabel('BOM options:'), alignment=Qt.AlignTop | Qt.AlignLeft)
        layout.addWidget(self._lst_bom)
        layout.addStretch()

        widget = QWidget()
        widget.setLayout(layout)
        return widget

    def _btn_browse_click(self):
        filename, _ = QFileDialog.getOpenFileName(
            self, 'Select design', '', 'KiCad design files (*.kicad_pro)'
        )
        if filename:
            self._txt_path.setText(filename)

    def _btn_process_click(self):
        try:
            design_filename = Path(self._txt_path.text().strip())
            if design_filename.is_file():
                self._console.clear()
                output_options = self._lst_outputs.get_checked_strings()
                bom_options = self._lst_bom.get_checked_strings()
                process_design(
                    str(design_filename), output_options, bom_options, self._console.write
                )
        except Exception as e:
            show_message_box(
                self, 'warning', 'Process design', f'Error processing design:\n{str(e)}'
            )


if __name__ == '__main__':

    from toolbox.tools.test_tool import run_tool

    run_tool(ViewProcessDesign, size=(700, 600))
