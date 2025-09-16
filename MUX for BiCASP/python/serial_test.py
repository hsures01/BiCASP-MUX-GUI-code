import serial
import sys

from sercom import *
from struct import *
from typing import List

import coloredlogs
import logging

logger = logging.getLogger(__name__)
coloredlogs.install(level='DEBUG', logger=logger)


def send_struct(
    ser: serial.Serial,
    xyz: List,
    n: int
) -> None:
    """
    :param ser: serial.Serial - Serial port handle
    :param xyz: List - contains x, y and z data
    :param n: int - number of blinks

    :return: None
    """
    x, y, z, N = xyz[0], xyz[1], xyz[2], n
    logger.info(f'Current values: x = {x}, y = {y}, z = {z}, N = {n}')
    data_to_send = pack('<hhhh', x, y, z, N)
    logger.info(data_to_send)
    logger.info(type(data_to_send))
    ser.write(data_to_send)


def send_test_data(
    ser: serial.Serial,
    wells_ls: List,
    num_cycles: int = 3,
    scan_rate: int = 1
) -> None:
    """
    Sends the test information to the microcontroller as a struct. Using 
    little-endian.
    :param ser: serial.Serial - Serial port handle
    :param wells_ls: List - contains which wells to be measured
    :param num_cycles: int - number of measurement cycles
    :param scan_rate: int - scan rate for each well (in seconds)

    :return: None
    """
    w1, w2, w3 = int(wells_ls[0]), int(wells_ls[1]), int(wells_ls[2])
    # w4, w5, w6 = wells_ls[3], wells_ls[4], wells_ls[5]
    # w7, w8, w9 = wells_ls[6], wells_ls[7], wells_ls[8]
    logger.info(f'{w1}, {w2}, {w3}, {num_cycles}')
    # data_to_send = pack('<hhhhhhhhhhh', w1, w2, w3, w4, w5, w6, w7, w8, w9, num_cycles, scan_rate)
    data_to_send = pack('<hhhh', w1, w2, w3, num_cycles)
    logger.info(data_to_send)
    logger.info(type(data_to_send))
    ser.write(data_to_send)


def main():
    ser = init_serial(port='COM5', baud_rate=57600, timeout=0.1)

    if ser is None:
        logger.info('Stopping the program.')
        logger.info('No serial port found.')
        sys.exit()

    while True:
        state = input('Send data: YES [1], NO [0]? >> ')

        if state == '1':
            xyz = [0, 1, 0]
            num = input('Blink N times? >> ')
            send_struct(ser=ser, xyz=xyz, n=int(num))
            logger.info('Data sent.')
        else:
            logger.info('Stopping the program.')
            break


if __name__ == '__main__':
    main()
