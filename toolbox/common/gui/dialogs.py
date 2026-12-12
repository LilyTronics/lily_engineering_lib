"""
Show a custom message box.
"""

from PySide6.QtWidgets import QFileDialog
from PySide6.QtWidgets import QMessageBox


def show_message_box(parent, message_type, title, message, buttons=QMessageBox.Ok):
    icons = {
        'information': QMessageBox.Information,
        'warning': QMessageBox.Warning,
        'critical': QMessageBox.Critical,
        'question': QMessageBox.Question,
    }

    msg_box = QMessageBox(parent)
    msg_box.setWindowTitle(title)
    msg_box.setText(message)
    msg_box.setStandardButtons(buttons)
    msg_box.setIcon(icons.get(message_type.lower(), QMessageBox.NoIcon))
    return msg_box.exec()




def show_save_file_dialog(parent, title, file_filter='All Files (*.*)', default_extension=''):
    file_path = None
    dialog = QFileDialog(parent)
    dialog.setWindowTitle(title)
    dialog.setAcceptMode(QFileDialog.AcceptSave)
    dialog.setNameFilter(file_filter)
    dialog.setDefaultSuffix(default_extension)

    if dialog.exec():
        file_path = dialog.selectedFiles()[0]

    return file_path


if __name__ == '__main__':

    from PySide6.QtWidgets import QApplication


    app = QApplication([])

    tests = [
        {
            'message_type': 'information',
            'title': 'Information Test',
            'message': 'This is an information message.',
            'buttons': QMessageBox.Ok,
        },
        {
            'message_type': 'warning',
            'title': 'Warning Test',
            'message': 'This is a warning message.',
            'buttons': QMessageBox.Ok | QMessageBox.Cancel,
        },
        {
            'message_type': 'critical',
            'title': 'Critical Test',
            'message': 'This is a critical error message.',
            'buttons': QMessageBox.Ok,
        },
        {
            'message_type': 'question',
            'title': 'Question Test',
            'message': 'Do you want to continue?',
            'buttons': QMessageBox.Yes | QMessageBox.No,
        },
    ]

    for test in tests:
        result = show_message_box(
            parent=None,
            message_type=test['message_type'],
            title=test['title'],
            message=test['message'],
            buttons=test['buttons'],
        )
        print(
            f'{test['message_type'].capitalize()}',
            f'returned: {QMessageBox.StandardButton(result).name}'
        )

    filename = show_save_file_dialog(None, 'Save file test')
    print(filename)

    app.quit()
