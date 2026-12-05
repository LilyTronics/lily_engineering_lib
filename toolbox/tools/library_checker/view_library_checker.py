"""
View for template tool.
"""

from PySide6.QtCore import Qt
from PySide6.QtCore import QThread
from PySide6.QtCore import QThreadPool
from PySide6.QtCore import QTimer
from PySide6.QtGui import QStandardItem
from PySide6.QtGui import QStandardItemModel
from PySide6.QtWidgets import QAbstractItemView
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QTreeView
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget

import toolbox.common.gui.gui_sizes as GuiSizes

from toolbox.common.checkers.design_blocks_checker import DesignBlocksChecker
from toolbox.common.checkers.erp_checker import ErpChecker
from toolbox.common.checkers.footprints_checker import FootprintsChecker
from toolbox.common.checkers.lib_test_project_checker import LibTestProjectsChecker
from toolbox.common.checkers.symbols_checker import SymbolsChecker
from toolbox.common.checkers.unused_items_checker import UnusedItemsChecker
from toolbox.common.gui.console_widget import ConsoleWidget
from toolbox.common.gui.gui_worker import GuiWorker


class ViewLibraryChecker(QWidget):

    _CHECKERS = {
        'Check symbols': SymbolsChecker,
        'Check footprints': FootprintsChecker,
        'Check unused items': UnusedItemsChecker,
        'Check design blocks': DesignBlocksChecker,
        'Check lib test projects': LibTestProjectsChecker,
        'Check ERP data': ErpChecker
    }

    def __init__(self):
        super().__init__()
        self._worker_pool = QThreadPool.globalInstance()
        self._worker_pool.setMaxThreadCount(QThread.idealThreadCount())
        self._workers = []
        btn_checks = QPushButton('Run checks', parent=self)
        btn_checks.clicked.connect(self._btn_checks_click)
        self._console = ConsoleWidget()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(*([GuiSizes.BOX_SPACING] * 4))
        layout.addWidget(self._create_tree(), stretch=60)
        layout.addWidget(btn_checks, alignment=Qt.AlignLeft)
        layout.addWidget(self._console, stretch=40)

        QTimer.singleShot(0, self._init)

    def _create_tree(self):
        self._tree = QTreeView()
        self._tree.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self._tree.setIndentation(10)
        self._model = QStandardItemModel()
        self._model.setHorizontalHeaderLabels(["Checks", "Results"])
        self._tree.setModel(self._model)
        self._tree.resizeColumnToContents(0)
        self._tree.resizeColumnToContents(1)
        return self._tree

    def _init(self):
        self._model.removeRows(0, self._model.rowCount())
        for name in self._CHECKERS:
            item_name = QStandardItem(name)
            item_result = QStandardItem('')
            self._model.appendRow([item_name, item_result])
        self._tree.resizeColumnToContents(0)
        self._tree.resizeColumnToContents(1)

    def _btn_checks_click(self):
        self._init()
        self._console.clear()
        self._console.write('Run checks . . .')
        del self._workers[:]
        for name, checker in self._CHECKERS.items():
            worker = GuiWorker(name, checker, self._console.write, self._on_worker_finish)
            self._workers.append(worker)
            self._worker_pool.start(worker)

    def _on_worker_finish(self, name, messages):
        items = self._model.findItems(
            name,
            Qt.MatchExactly | Qt.MatchRecursive
        )
        if items:
            parent = items[0]
            index = parent.index()
            self._model.setData(index.siblingAtColumn(1), f'{len(messages)} messages')
            if len(messages) > 0:
                for message in messages:
                    parent.appendRow([
                        QStandardItem(message['item']),
                        QStandardItem(message['message'])
                    ])
                self._tree.expand(index)
        self._tree.resizeColumnToContents(0)
        self._tree.resizeColumnToContents(1)


if __name__ == '__main__':

    from toolbox.tools.test_tool import run_tool

    run_tool(ViewLibraryChecker)
