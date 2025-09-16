from PyQt5.QtWidgets import QDialog
from PyQt5.QtWidgets import QDialogButtonBox
from PyQt5.QtWidgets import QVBoxLayout
from PyQt5.QtWidgets import QLabel


class CustomDialog(QDialog):
    def __init__(self, parent=None):
        """
        CustomDialog class constructor.

        :return: None
        """
        super().__init__(parent)

        self.setWindowTitle('You want to quit?')

        qd_btn = QDialogButtonBox.Ok | QDialogButtonBox.Cancel

        self.button_box = QDialogButtonBox(qd_btn)
        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)

        self.layout = QVBoxLayout()
        msg = QLabel('Are you sure you want to exit the program')
        self.layout.addWidget(msg)
        self.layout.addWidget(self.button_box)
        self.setLayout(self.layout)
