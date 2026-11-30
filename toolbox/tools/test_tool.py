"""
Runs the tool in a separate app.
"""

import sys

from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication


def run_tool(tool_view, size=(600, 400), pos=(100, 50)):
    # Icon is in lib folder
    icon_path = Path(__file__).resolve().parent.parent / 'lib' / 'app.ico'

    app = QApplication(sys.argv)
    app.setApplicationName('Test Tool App')
    app.setWindowIcon(QIcon(str(icon_path)))

    widget = tool_view()
    widget.resize(*size)
    widget.move(*pos)
    widget.show()

    sys.exit(app.exec())


if __name__ == '__main__':

    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QLabel
    from PySide6.QtWidgets import QVBoxLayout
    from PySide6.QtWidgets import QWidget


    class _TestTool(QWidget):

        def __init__(self):
            super().__init__()

            # Layout depends on tool, define your layout here
            layout = QVBoxLayout(self)
            label = QLabel('Run test tool')
            label.setAlignment(Qt.AlignTop | Qt.AlignLeft)
            label.setStyleSheet('font-size: 16px;')
            layout.addWidget(label)

    run_tool(_TestTool)
