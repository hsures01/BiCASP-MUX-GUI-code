#pragma once

#include <Arduino.h>
#include <gpio.h>

struct myData {
    int w1;         // 2-byte
    int w2;         // 2-byte
    int w3;         // 2-byte
    int w4;         // 2-byte
    int w5;         // 2-byte
    int w6;         // 2-byte
    int w7;         // 2-byte
    int w8;         // 2-byte
    int w9;         // 2-byte
    int w10;        // 2-byte
    int w11;        // 2-byte
    int w12;        // 2-byte
    int w13;        // 2-byte
    int w14;        // 2-byte
    int w15;        // 2-byte
    int w16;        // 2-byte
    int w17;        // 2-byte
    int w18;        // 2-byte
    int w19;        // 2-byte
    int w20;        // 2-byte
    int w21;        // 2-byte
    int w22;        // 2-byte
    int w23;        // 2-byte
    int w24;        // 2-byte
    int N;          // 2-byte - number of cycles
    int scan_rate;  // 2-byte - number of cycles
};

union dataFromPython {
    myData data;
    byte b[DATA_SIZE];
};

extern void generate_delay(const int scan_rate);
