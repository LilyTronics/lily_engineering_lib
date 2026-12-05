"""
Worker thread for GUI applications.
"""

from PySide6.QtCore import QObject
from PySide6.QtCore import QRunnable
from PySide6.QtCore import Signal
from PySide6.QtCore import Slot


class WorkerSignals(QObject):
    log = Signal(str)
    finish = Signal(str, list)


class GuiWorker(QRunnable):

    def __init__(self, name, checker_class, log, on_finish):
        super().__init__()
        self._name = name
        self._checker_class = checker_class
        self._signals = WorkerSignals()
        self._signals.log.connect(log)
        self._signals.finish.connect(on_finish)

    @Slot()
    def run(self):
        self._signals.log.emit(f'Run: {self._name} . . .')
        messages = []
        try:
            self._checker_class.stdout = self._signals.log.emit
            messages = self._checker_class.run()
            self._signals.log.emit(f'{self._name} finished')
        except Exception as e:
            self._signals.log.emit(f'Error in {self._name}')
            self._signals.log.emit(str(e))
            messages.append({'item': 'ERROR', 'message': str(e)})
        self._signals.finish.emit(self._name, messages)


if __name__ == "__main__":

    from toolbox.common.checkers.symbols_checker import SymbolsChecker

    def _log(message):
        print(message)

    def _on_finish(name, messages):
        print(name, messages)

    worker = GuiWorker('Symbols checker', SymbolsChecker, _log, _on_finish)
    worker.run()
