import sys
import os

from PyQt5 import QtWidgets
from PyQt5 import QtWidgets
from PyQt5 import uic
from PyQt5 import QtCore
from PyQt5 import QtSerialPort
from PyQt5.QtGui import QGuiApplication
from PyQt5.QtWidgets import qApp
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import QApplication

from custom_dialog import *
from sercom import get_serial_ports
from struct import *
from functools import partial
from datetime import datetime

import coloredlogs
import logging

logger = logging.getLogger(__name__)
coloredlogs.install(level='DEBUG', logger=logger)


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, *args, **kwargs) -> None:
        """
        MainWindow class constructor.

        :return: None
        """
        super(MainWindow, self).__init__(*args, **kwargs)
        self.cw_dir = os.getcwd()
        uic.loadUi(os.path.join(os.path.dirname(self.cw_dir),
                   'MURI_Multiplexer', 'python', 'mux_controller.ui'), self)
        self.setFixedSize(470, 678)

        logger.info('Loaded the UI.')
        logger.info('Welcome to MUX Controller.')
        self.txt_status.append('Welcome to MUX Controller.')

        current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.txt_status.append(f'Current date: {current_date}')

        self.txt_timeout.setEnabled(False)
        self.btn_about.setEnabled(False)

        # Test settings
        self.wells_ls = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        self.comports_ls = ['COM1']
        self.selected_comport = self.comports_ls[0]

        # Checkboxes
        self.chk_1.stateChanged.connect(partial(self.update_chk_status, 1))
        self.chk_2.stateChanged.connect(partial(self.update_chk_status, 2))
        self.chk_3.stateChanged.connect(partial(self.update_chk_status, 3))
        self.chk_4.stateChanged.connect(partial(self.update_chk_status, 4))
        self.chk_5.stateChanged.connect(partial(self.update_chk_status, 5))
        self.chk_6.stateChanged.connect(partial(self.update_chk_status, 6))
        self.chk_7.stateChanged.connect(partial(self.update_chk_status, 7))
        self.chk_8.stateChanged.connect(partial(self.update_chk_status, 8))
        self.chk_9.stateChanged.connect(partial(self.update_chk_status, 9))
        self.chk_10.stateChanged.connect(partial(self.update_chk_status, 10))
        self.chk_11.stateChanged.connect(partial(self.update_chk_status, 11))
        self.chk_12.stateChanged.connect(partial(self.update_chk_status, 12))
        self.chk_13.stateChanged.connect(partial(self.update_chk_status, 13))
        self.chk_14.stateChanged.connect(partial(self.update_chk_status, 14))
        self.chk_15.stateChanged.connect(partial(self.update_chk_status, 15))
        self.chk_16.stateChanged.connect(partial(self.update_chk_status, 16))
        self.chk_17.stateChanged.connect(partial(self.update_chk_status, 17))
        self.chk_18.stateChanged.connect(partial(self.update_chk_status, 18))
        self.chk_19.stateChanged.connect(partial(self.update_chk_status, 19))
        self.chk_20.stateChanged.connect(partial(self.update_chk_status, 20))
        self.chk_21.stateChanged.connect(partial(self.update_chk_status, 21))
        self.chk_22.stateChanged.connect(partial(self.update_chk_status, 22))
        self.chk_23.stateChanged.connect(partial(self.update_chk_status, 23))
        self.chk_24.stateChanged.connect(partial(self.update_chk_status, 24))

        # Combobox events:
        self.cb_baudrate.activated.connect(self.update_baud_rate)
        self.cb_scanrate.activated.connect(self.update_scan_rate)
        self.cb_comport.activated.connect(self.update_comport)

        # Button events:
        self.btn_refresh.clicked.connect(self.sercom_refresh)
        self.btn_connect.clicked.connect(self.sercom_connect)
        self.btn_exit.clicked.connect(self.exit_menu_button_on_click)
        self.btn_reset.clicked.connect(self.reset)
        self.btn_start.clicked.connect(self.start_test)

        self.serial = QtSerialPort.QSerialPort()

    def exit_menu_button_on_click(
        self
    ) -> None:
        """
        Exits the program using menu button.

        :return: None
        """
        dlg = CustomDialog(self)
        if dlg.exec():
            logger.info('Successfully exited.')
            qApp.quit()
        else:
            pass

    def update_chk_status(
        self,
        well_number: int
    ) -> None:
        """
        Updates wells to measure - location: 1 to 9.

        :well_number: int - Well to measure - updated from checkboxes
        :return: None
        """
        if well_number == 1:
            if self.chk_1.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 2:
            if self.chk_2.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 3:
            if self.chk_3.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 4:
            if self.chk_4.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 5:
            if self.chk_5.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 6:
            if self.chk_6.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 7:
            if self.chk_7.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 8:
            if self.chk_8.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 9:
            if self.chk_9.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 10:
            if self.chk_10.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 11:
            if self.chk_11.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 12:
            if self.chk_12.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 13:
            if self.chk_13.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 14:
            if self.chk_14.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 15:
            if self.chk_15.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 16:
            if self.chk_16.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 17:
            if self.chk_17.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 18:
            if self.chk_18.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 19:
            if self.chk_19.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 20:
            if self.chk_20.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 21:
            if self.chk_21.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 22:
            if self.chk_22.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 23:
            if self.chk_23.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        elif well_number == 24:
            if self.chk_24.isChecked():
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Enabled Well {well_number}.')
                self.wells_ls[well_number-1] = 1
            else:
                curr_time = datetime.now().strftime('%H:%M:%S')
                self.txt_status.append(
                    f'[{curr_time}] Disabled Well {well_number}.')
                self.wells_ls[well_number-1] = 0
        else:
            logger.info('Invalid well number.')

        logger.info(f'Active Wells: {self.wells_ls}')

    def reset(
        self
    ) -> None:
        """
        Resets the program back to the initial settings.

        :return: None
        """
        self.wells_ls = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        self.chk_1.setChecked(True)
        self.chk_2.setChecked(False)
        self.chk_3.setChecked(False)
        self.chk_4.setChecked(False)
        self.chk_5.setChecked(False)
        self.chk_6.setChecked(False)
        self.chk_7.setChecked(False)
        self.chk_8.setChecked(False)
        self.chk_9.setChecked(False)
        self.chk_10.setChecked(False)
        self.chk_11.setChecked(False)
        self.chk_12.setChecked(False)
        self.chk_13.setChecked(False)
        self.chk_14.setChecked(False)
        self.chk_15.setChecked(False)
        self.chk_16.setChecked(False)
        self.chk_17.setChecked(False)
        self.chk_18.setChecked(False)
        self.chk_19.setChecked(False)
        self.chk_20.setChecked(False)
        self.chk_21.setChecked(False)
        self.chk_22.setChecked(False)
        self.chk_23.setChecked(False)
        self.chk_24.setChecked(False)
        self.cb_baudrate.setCurrentIndex(0)
        self.cb_scanrate.setCurrentIndex(0)
        self.cb_comport.setCurrentIndex(0)
        self.txt_num_cycles.setText('3')
        self.txt_timeout.setText('0.1')

        curr_time = datetime.now().strftime('%H:%M:%S')
        self.txt_status.append(f'[{curr_time}] -- Resetting ... --')
        self.txt_status.append(f'[{curr_time}] Baud rate set to 9600 bps.')
        self.txt_status.append(f'[{curr_time}] Scan rate set to 1 sec.')
        self.txt_status.append(f'[{curr_time}] Number of cycles set to 3.')
        self.txt_status.append(f'[{curr_time}] Sercom timeout set to 0.1 sec.')
        self.txt_status.append(
            f'[{curr_time}] Sercom timeout set to {self.cb_comport.currentText()}.')
        self.txt_status.append(f'[{curr_time}] Reverting the settings.')

    def sercom_refresh(
        self
    ) -> None:
        """
        Refreshes the serial com ports. Updates the list of ports and the comport combobox.

        :return: None
        """
        self.comports_ls = get_serial_ports()
        self.cb_comport.clear()
        self.cb_comport.addItems(self.comports_ls)
        logger.info(self.comports_ls)

    def sercom_connect(
        self
    ) -> None:
        """
        After com port refresh, it connects to the selected com port, and updates
        the serial com port object defined in the class.

        :return: None
        """
        self.serial.setPortName(self.selected_comport)

        baud_rate = int(self.cb_baudrate.currentText())
        if baud_rate == 9600:
            self.serial.setBaudRate(QtSerialPort.QSerialPort.Baud9600)
        elif baud_rate == 19200:
            self.serial.setBaudRate(QtSerialPort.QSerialPort.Baud19200)
        elif baud_rate == 57600:
            self.serial.setBaudRate(QtSerialPort.QSerialPort.Baud57600)
        elif baud_rate == 115200:
            self.serial.setBaudRate(QtSerialPort.QSerialPort.Baud115200)
        else:
            self.serial.setBaudRate(QtSerialPort.QSerialPort.Baud9600)

        self.serial.setParity(QtSerialPort.QSerialPort.NoParity)
        self.serial.setStopBits(QtSerialPort.QSerialPort.OneStop)
        self.serial.open(QtCore.QIODevice.ReadWrite)
        self.serial.setDataTerminalReady(True)

        if self.serial.isOpen():
            logger.info(f'Connected to {self.selected_comport}')
        else:
            logger.info(f'Cannot connect to {self.selected_comport}')

    def update_baud_rate(
        self
    ) -> None:
        """
        Updates the baud rate selection from the combobox and logs it.
        :return: None
        """
        curr_time = datetime.now().strftime('%H:%M:%S')
        current_baud_rate = self.cb_baudrate.currentText()
        baud_rate_msg = f'[{curr_time}] Set baud rate to {current_baud_rate} bps.'
        self.txt_status.append(baud_rate_msg)

    def update_scan_rate(
        self
    ) -> None:
        """
        Updates the scan rate selection from the combobox and logs it.
        :return: None
        """
        curr_time = datetime.now().strftime('%H:%M:%S')
        current_scan_rate = self.cb_scanrate.currentText()
        scan_rate_msg = f'[{curr_time}] Set scan rate to {current_scan_rate}.'
        self.txt_status.append(scan_rate_msg)

    def update_comport(
        self
    ) -> None:
        """
        Updates the current COM port selected and logs it.
        
        :return: None
        """
        curr_time = datetime.now().strftime('%H:%M:%S')
        self.selected_comport = self.cb_comport.currentText()
        logger.info(f'Selected COM port: {self.selected_comport}')
        self.txt_status.append(
            f'[{curr_time}] Selected COM port: {self.selected_comport}')

    @QtCore.pyqtSlot()
    def start_test(
        self
    ) -> None:
        """
        Sends test information to the microcontroller.

        :return: None
        """
        if all(e == 0 for e in self.wells_ls):
            logger.info('Caution! All wells are disabled.')

        if (int(self.txt_num_cycles.text()) <= 0):
            logger.info('Caution! Only positive number of cycles is allowed.')
            neg_num_warn = QMessageBox()
            neg_num_warn.setText('Non positive entry - Number of Cycles')
            neg_num_warn.setInformativeText(
                'Caution! Only positive number of cycles is allowed.')
            neg_num_warn.setWindowTitle('Caution!')
            neg_num_warn.setIcon(QMessageBox.Icon.Warning)
            neg_num_warn.exec_()
        else:
            logger.info('Starting the test.')
            self.txt_status.append('Starting the test.')
            self.serial.write(self.pack_data())

    def pack_data(
        self
    ) -> bytes:
        """
        Packs the test configuration and returns the struct.

        :return: bytes - struct containing the test configuration
        """
        curr_time = datetime.now().strftime('%H:%M:%S')
        N = int(self.txt_num_cycles.text())

        if self.cb_scanrate.currentText() == '1 ms':
            sr = 1
        elif self.cb_scanrate.currentText() == '100 ms':
            sr = 100
        elif self.cb_scanrate.currentText() == '1 sec':
            sr = 1000
        elif self.cb_scanrate.currentText() == '30 sec':
            sr = 30
        elif self.cb_scanrate.currentText() == '1 min':
            sr = 60
        elif self.cb_scanrate.currentText() == '3 min':
            sr = 180
        elif self.cb_scanrate.currentText() == '5 min':
            sr = 300
        elif self.cb_scanrate.currentText() == '10 min':
            sr = 600
        elif self.cb_scanrate.currentText() == '30 min':
            sr = 1800
        elif self.cb_scanrate.currentText() == '60 min':
            sr = 3600
        else:
            sr = 60  # Default is 1 min.


        w1, w2, w3, w4, w5, w6 = int(self.wells_ls[0]), int(
            self.wells_ls[1]), int(self.wells_ls[2]), int(
			self.wells_ls[3]), int(self.wells_ls[4]), int(
			self.wells_ls[5])
        w7, w8, w9, w10, w11, w12 = int(self.wells_ls[6]), int(
            self.wells_ls[7]), int(self.wells_ls[8]), int(
			self.wells_ls[9]), int(self.wells_ls[10]), int(
			self.wells_ls[11])
        w13, w14, w15, w16, w17, w18 = int(self.wells_ls[12]), int(
            self.wells_ls[13]), int(self.wells_ls[14]), int(
			self.wells_ls[15]), int(self.wells_ls[16]), int(
			self.wells_ls[17])
        w19, w20, w21, w22, w23, w24 = int(self.wells_ls[18]), int(
            self.wells_ls[19]), int(self.wells_ls[20]), int(
			self.wells_ls[21]), int(self.wells_ls[22]), int(
			self.wells_ls[23])

        # w1, w2, w3 = int(self.wells_ls[0]), int(
        #     self.wells_ls[1]), int(self.wells_ls[2])
        # w4, w5, w6 = int(self.wells_ls[3]), int(
        #     self.wells_ls[4]), int(self.wells_ls[5])
        # w7, w8, w9 = int(self.wells_ls[6]), int(
        #     self.wells_ls[7]), int(self.wells_ls[8])

        self.txt_status.append(f'[{curr_time}] Test configuration set.')

        data_to_send = pack('<hhhhhhhhhhhhhhhhhhhhhhhhhh', 
                            w1, w2, w3, w4, w5, w6, 
                            w7, w8, w9, w10, w11, w12, 
                            w13, w14, w15, w16, w17, w18, 
                            w19, w20, w21, w22, w23, w24, 
                            N, sr)
        
        # data_to_send = pack('<hhhhhhhhhhh', w1, w2, w3,
        #                     w4, w5, w6, w7, w8, w9, N, sr)
        return data_to_send


def main():
    # Handle high resolution displays:
    if hasattr(QtCore.Qt, 'AA_EnableHighDpiScaling'):
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    if hasattr(QtCore.Qt, 'AA_UseHighDpiPixmaps'):
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)

    app = QtWidgets.QApplication(sys.argv)

    _main = MainWindow()
    _main.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
