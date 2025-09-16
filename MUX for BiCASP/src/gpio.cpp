#include <Arduino.h>
#include <gpio.h>

void gpio_setup(void) {
    pinMode(LED_PIN, OUTPUT);

    pinMode(MUX1_EN, OUTPUT);
    pinMode(MUX2_EN, OUTPUT);
    pinMode(MUX3_EN, OUTPUT);

    pinMode(M1_S0, OUTPUT);
    pinMode(M1_S1, OUTPUT);
    pinMode(M1_S2, OUTPUT);

    pinMode(M2_S0, OUTPUT);
    pinMode(M2_S1, OUTPUT);
    pinMode(M2_S2, OUTPUT);

    pinMode(M3_S0, OUTPUT);
    pinMode(M3_S1, OUTPUT);
    pinMode(M3_S2, OUTPUT);
     
    digitalWrite(LED_PIN, LOW);
   
    digitalWrite(MUX1_EN, HIGH);
    digitalWrite(MUX2_EN, HIGH);
    digitalWrite(MUX3_EN, HIGH);
   
    digitalWrite(M1_S0, LOW);
    digitalWrite(M1_S1, LOW);
    digitalWrite(M1_S2, LOW);
   
    digitalWrite(M2_S0, LOW);
    digitalWrite(M2_S1, LOW);
    digitalWrite(M2_S2, LOW);
   
    digitalWrite(M3_S0, LOW);
    digitalWrite(M3_S1, LOW);
    digitalWrite(M3_S2, LOW);
}
