"""
Console widget for writing log messages.
"""

from PySide6.QtWidgets import QPlainTextEdit


class ConsoleWidget(QPlainTextEdit):

    def __init__(self):
        super().__init__()
        self.setReadOnly(True)

    def write(self, message):
        self.appendPlainText(message)


if __name__ == '__main__':

    import sys

    from PySide6.QtWidgets import QApplication
    from PySide6.QtWidgets import QVBoxLayout
    from PySide6.QtWidgets import QWidget

    app = QApplication(sys.argv)
    app.setApplicationName('Test widget console')

    widget = QWidget()
    widget.resize(600, 400)

    console = ConsoleWidget()

    layout = QVBoxLayout(widget)
    layout.addWidget(console)
    widget.show()

    console.write('log message')

    sys.exit(app.exec())
