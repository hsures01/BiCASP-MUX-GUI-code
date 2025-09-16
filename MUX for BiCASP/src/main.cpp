#include <Arduino.h>
#include <util/delay.h>

#include <util.h>
#include <gpio.h>

byte d[DATA_SIZE];
dataFromPython dfp;

void short_blink(void);

void setup() {
    Serial.begin(BAUD_RATE);

    pinMode(LED_PIN, OUTPUT);
    digitalWrite(LED_PIN, LOW);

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
    _delay_ms(10);
}

void loop() {
    // Read serial data:
    if  (Serial.available() < DATA_SIZE) return;
    for (byte n = 0; n < DATA_SIZE; ++n) d[n] = Serial.read();
    for (byte n = 0; n < DATA_SIZE; ++n) dfp.b[n] = d[n];

    /* * * * * * * * * * * * * * * * * * * * * *
     * WELL STRUCTURE  3-by-3  * * * * * * * * *
     * * |---|---|---|       |----|----|----|  *
     * * |-1-|-2-|-3-|       |R1C1|R1C2|R1C3|  *
     * * |---|---|---|       |----|----|----|  *
     * * |-4-|-5-|-6-|   =   |R2C1|R2C2|R2C3|  *
     * * |---|---|---|       |----|----|----|  *
     * * |-7-|-8-|-9-|       |R3C1|R3C2|R3C3|  *
     * * |---|---|---|       |----|----|----|  *
     * * * * * * * * * * * * * * * * * * * * * *
     */

    /* * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *
     * WELL STRUCTURE  4-by-6  * * * * * * * * * * * * * * * * * * * * * * * * * * *
     * * |----|----|----|----|----|----|         |----|----|----|----|----|----|   *
     * * |-01-|-02-|-03-|-04-|-05-|-06-|         |R1C1|R1C2|R1C3|R1C4|R1C5|R1C6|   *
     * * |----|----|----|----|----|----|         |----|----|----|----|----|----|   *
     * * |-07-|-08-|-09-|-10-|-11-|-12-|         |R2C1|R2C2|R2C3|R2C4|R2C5|R2C6|   *
     * * |----|----|----|----|----|----|    =    |----|----|----|----|----|----|   *
     * * |-13-|-14-|-15-|-16-|-17-|-18-|         |R3C1|R3C2|R3C3|R3C4|R3C5|R2C6|   *
     * * |----|----|----|----|----|----|         |----|----|----|----|----|----|   *
     * * |-19-|-20-|-21-|-22-|-23-|-24-|         |R4C1|R4C2|R4C3|R4C4|R4C5|R4C6|   *
     * * |----|----|----|----|----|----|         |----|----|----|----|----|----|   *
     * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *
     */

    /*
     * RE: White (Port 1)
     * WE: Green (Port 2)
     * CE: Black (Port 3)
     */

    /*
     * Note: Columns are WEs. Port 2 is controlled by MUX2.
    */

    // Test routine:
    for (auto i = 0; i < dfp.data.N; ++i) {
        // Well 1: ROW 1, COLUMN 1
        if (dfp.data.w1 == 1) {
            short_blink();
            // Digital code: MUX1: 000
            // Digital code: MUX2: 000
            // Digital code: MUX3: 000
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 2: ROW 1, COLUMN 2
        if (dfp.data.w2 == 1) {
            short_blink();
            // Digital code: MUX1: 000
            // Digital code: MUX2: 001
            // Digital code: MUX3: 000
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 3: ROW 1, COLUMN 3
        if (dfp.data.w3 == 1) {
            short_blink();
            // Digital code: MUX1: 000
            // Digital code: MUX2: 010
            // Digital code: MUX3: 000
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 4: ROW 1, COLUMN 4
        if (dfp.data.w4 == 1) {
            short_blink();
            // Digital code: MUX1: 000
            // Digital code: MUX2: 011
            // Digital code: MUX3: 000
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 5: ROW 1, COLUMN 5
        if (dfp.data.w5 == 1) {
            short_blink();
            // Digital code: MUX1: 000
            // Digital code: MUX2: 100
            // Digital code: MUX3: 000
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 6: ROW 1, COLUMN 6
        if (dfp.data.w6 == 1) {
            short_blink();
            // Digital code: MUX1: 000
            // Digital code: MUX2: 101
            // Digital code: MUX3: 000
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 7: ROW 2, COLUMN 1
        if (dfp.data.w7 == 1) {
            short_blink();
            // Digital code: MUX1: 001
            // Digital code: MUX2: 000
            // Digital code: MUX3: 001
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 8: ROW 2, COLUMN 2
        if (dfp.data.w8 == 1) {
            short_blink();
            // Digital code: MUX1: 001
            // Digital code: MUX2: 001
            // Digital code: MUX3: 001
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 9: ROW 2, COLUMN 3
        if (dfp.data.w9 == 1) {
            short_blink();
            // Digital code: MUX1: 001
            // Digital code: MUX2: 010
            // Digital code: MUX3: 001
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 10: ROW 2, COLUMN 4
        if (dfp.data.w10 == 1) {
            short_blink();
            // Digital code: MUX1: 001
            // Digital code: MUX2: 011
            // Digital code: MUX3: 001
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 11: ROW 2, COLUMN 5
        if (dfp.data.w11 == 1) {
            short_blink();
            // Digital code: MUX1: 001
            // Digital code: MUX2: 100
            // Digital code: MUX3: 001
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 12: ROW 2, COLUMN 6
        if (dfp.data.w12 == 1) {
            short_blink();
            // Digital code: MUX1: 001
            // Digital code: MUX2: 101
            // Digital code: MUX3: 001
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, LOW); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, LOW); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 13: ROW 3, COLUMN 1
        if (dfp.data.w13 == 1) {
            short_blink();
            // Digital code: MUX1: 010
            // Digital code: MUX2: 000
            // Digital code: MUX3: 010
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 14: ROW 3, COLUMN 2
        if (dfp.data.w14 == 1) {
            short_blink();
            // Digital code: MUX1: 010
            // Digital code: MUX2: 001
            // Digital code: MUX3: 010
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 15: ROW 3, COLUMN 3
        if (dfp.data.w15 == 1) {
            short_blink();
            // Digital code: MUX1: 010
            // Digital code: MUX2: 010
            // Digital code: MUX3: 010
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 16: ROW 3, COLUMN 4
        if (dfp.data.w16 == 1) {
            short_blink();
            // Digital code: MUX1: 010
            // Digital code: MUX2: 011
            // Digital code: MUX3: 010
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 17: ROW 3, COLUMN 5
        if (dfp.data.w17 == 1) {
            short_blink();
            // Digital code: MUX1: 010
            // Digital code: MUX2: 100
            // Digital code: MUX3: 010
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 18: ROW 3, COLUMN 6
        if (dfp.data.w18 == 1) {
            short_blink();
            // Digital code: MUX1: 010
            // Digital code: MUX2: 101
            // Digital code: MUX3: 010
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, LOW);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, LOW);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 19: ROW 4, COLUMN 1
        if (dfp.data.w19 == 1) {
            short_blink();
            // Digital code: MUX1: 011
            // Digital code: MUX2: 000
            // Digital code: MUX3: 011
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 20: ROW 4, COLUMN 2
        if (dfp.data.w20 == 1) {
            short_blink();
            // Digital code: MUX1: 011
            // Digital code: MUX2: 001
            // Digital code: MUX3: 011
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 21: ROW 4, COLUMN 3
        if (dfp.data.w21 == 1) {
            short_blink();
            // Digital code: MUX1: 011
            // Digital code: MUX2: 010
            // Digital code: MUX3: 011
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 22: ROW 4, COLUMN 4
        if (dfp.data.w22 == 1) {
            short_blink();
            // Digital code: MUX1: 011
            // Digital code: MUX2: 011
            // Digital code: MUX3: 011
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, LOW); digitalWrite(M2_S1, HIGH); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 23: ROW 4, COLUMN 5
        if (dfp.data.w23 == 1) {
            short_blink();
            // Digital code: MUX1: 011
            // Digital code: MUX2: 100
            // Digital code: MUX3: 011
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, LOW);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }

        // Well 24: ROW 4, COLUMN 6
        if (dfp.data.w24 == 1) {
            short_blink();
            // Digital code: MUX1: 011
            // Digital code: MUX2: 101
            // Digital code: MUX3: 011
            digitalWrite(M1_S2, LOW); digitalWrite(M1_S1, HIGH); digitalWrite(M1_S0, HIGH);
            digitalWrite(M2_S2, HIGH); digitalWrite(M2_S1, LOW); digitalWrite(M2_S0, HIGH);
            digitalWrite(M3_S2, LOW); digitalWrite(M3_S1, HIGH); digitalWrite(M3_S0, HIGH);
            generate_delay(dfp.data.scan_rate);
        }
        
    }
}

void short_blink(void) {
    digitalWrite(LED_PIN, HIGH);
    _delay_ms(40);
    digitalWrite(LED_PIN, LOW);
    _delay_ms(40);
}
