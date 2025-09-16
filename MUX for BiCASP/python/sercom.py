import sys
import glob
import serial
import serial.tools.list_ports
import coloredlogs
import logging

from typing import List
from typing import Any

logger = logging.getLogger(__name__)
coloredlogs.install(level='DEBUG', logger=logger)

BAUD_RATES = [50, 75, 110, 134, 150, 200, 300, 600, 1200,
              1800, 2400, 4800, 9600, 19200, 38400, 57600, 115200]


class UnsupportedBaudRate(Exception):
    """
    Exception raised when an unsupported baud rate has been entered.
    """

    def __init__(self, baud_rate):
        self.baud_rate = baud_rate
        self.error_msg = 'Baud rate {} is not supported'.format(baud_rate)
        super().__init__(self.error_msg)


def get_serial_ports() -> List[Any]:
    """
    Returns the serial ports as a list. For unsupported or unknown platforms, it throws EnvironmentError.
    :param: None
    :return: The list of serial ports available on the system
    """
    if sys.platform.startswith('win'):
        ports = [f'COM{(i + 1)}' for i in range(256)]
    elif sys.platform.startswith('linux') or sys.platform.startswith('cygwin'):
        # this excludes your current terminal "/dev/tty"
        ports = glob.glob('/dev/tty[A-Za-z]*')
    elif sys.platform.startswith('darwin'):
        ports = glob.glob('/dev/tty.*')
    else:
        logger.error('Unsupported OS platform.')
        raise EnvironmentError('Unsupported platform')

    serial_ports = []
    for port in ports:
        try:
            s = serial.Serial(port)
            s.close()
            serial_ports.append(port)
        except (OSError, serial.SerialException):
            pass
    return serial_ports


def init_serial(
    port: str = 'COM3',
    baud_rate: int = 57600,
    timeout: float = 0.1
) -> serial.Serial:
    """
    Initializes the serial communication between the host computer and the microcontroller.
    :param: port: str - Port to which the device is connected
    :param: baud_rate: int - Baud rate (57600 is default)
    :param: timeout: float - Serial port timeout
    :return: Serial handle
    """
    if baud_rate not in BAUD_RATES:
        logger.error(f'Unsupported baud rate: {baud_rate}.')
        raise UnsupportedBaudRate(baud_rate=baud_rate)

    logger.info(f'Serial port: {port}, baud rate: {baud_rate}.')
    try:
        ser = serial.Serial(port=port, baudrate=baud_rate, timeout=timeout)
        ser.close()
        ser.open()
        logger.info(f'Serial port initialized: {port}.')
        return ser
    except serial.SerialException:
        logger.info(f'Port {port} not found...')
        return None
