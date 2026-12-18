"""
Check list box widget.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidget
from PySide6.QtWidgets import QListWidgetItem


class CheckListBox(QListWidget):

    def add_list_items(self, items):
        for text in items:
            item = QListWidgetItem(text)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Unchecked)
            self.addItem(item)

    def get_checked_strings(self):
        return [
            self.item(i).text()
            for i in range(self.count())
            if self.item(i).checkState() == Qt.CheckState.Checked
        ]

    def set_checked_strings(self, items):
        for i in range(self.count()):
            if self.item(i).text() in items:
                self.item(i).setCheckState(Qt.CheckState.Checked)


if __name__ == '__main__':

    import sys

    from PySide6.QtWidgets import QApplication
    from PySide6.QtWidgets import QPushButton
    from PySide6.QtWidgets import QVBoxLayout
    from PySide6.QtWidgets import QWidget


    class TestView(QWidget):

        def __init__(self):
            super().__init__()
            layout = QVBoxLayout(self)

            self._checklist = CheckListBox()
            self._checklist.add_list_items(["ham", "spam", "eggs"])
            self._checklist.set_checked_strings(["ham", "eggs"])

            btn_check = QPushButton('Check')
            btn_check.clicked.connect(self._btn_check_click)

            layout.addWidget( self._checklist)
            layout.addWidget(btn_check)

        def _btn_check_click(self):
            print( self._checklist.get_checked_strings())


    app = QApplication(sys.argv)

    window = TestView()
    window.resize(300, 250)
    window.show()

    sys.exit(app.exec())
