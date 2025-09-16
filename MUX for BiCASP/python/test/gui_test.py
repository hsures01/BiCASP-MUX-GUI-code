import sys
import os

from PyQt5 import QtWidgets
from PyQt5 import QtWidgets
from PyQt5 import uic
from PyQt5.QtGui import QGuiApplication
from PyQt5.QtWidgets import QApplication

import coloredlogs
import logging

logger = logging.getLogger(__name__)
coloredlogs.install(level='DEBUG', logger=logger)


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.cw_dir = os.getcwd()
        uic.loadUi(os.path.join(os.path.dirname(self.cw_dir), 'MURI_Multiplexer', 'python', 'mux_controller.ui'), self)


def main():
    app = QtWidgets.QApplication(sys.argv)

    _main = MainWindow()
    _main.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
