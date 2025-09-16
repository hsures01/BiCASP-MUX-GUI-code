#pragma once

#include <Arduino.h>

static constexpr uint16_t BAUD_RATE {57600};
static constexpr uint8_t  DATA_SIZE {52};

#define LED_PIN 10

#define MUX1_EN 4
#define MUX2_EN 18
#define MUX3_EN 8

#define M1_S0 19
#define M1_S1 2
#define M1_S2 3

#define M2_S0 15
#define M2_S1 16
#define M2_S2 17

#define M3_S0 5
#define M3_S1 6
#define M3_S2 7

extern void gpio_setup(void);
