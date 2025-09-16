#include <Arduino.h>
#include <util.h>

void generate_delay(const int scan_rate) {
    if (scan_rate == 1) {
        // 1 ms scan rate
        _delay_ms(1);
    }
    else if (scan_rate == 100) {
        // 100 ms scan rate
        _delay_ms(100);
    }
    else if (scan_rate == 1000) {
        // 1 s scan rate
        _delay_ms(1000);
    }
    else if (scan_rate == 30) {
        // 30 s scan rate
        for (int i = 0; i < 3; ++i) 
            _delay_ms(10000);
    }
    else if (scan_rate == 60) {
        // 1 min scan rate
        for (int i = 0; i < 6; ++i) 
            _delay_ms(10000);
    }
    else if (scan_rate == 180) {
        // 3 min scan rate
        for (int i = 0; i < 18; ++i) 
            _delay_ms(10000);
    }
    else if (scan_rate == 300) {
        // 5 min scan rate
        for (int i = 0; i < 30; ++i) 
            _delay_ms(10000);
    }
    else if (scan_rate == 600) {
        // 10 min scan rate
        for (int i = 0; i < 60; ++i) 
            _delay_ms(10000);
    }
    else if (scan_rate == 1800) {
        // 30 min scan rate
        for (int i = 0; i < 180; ++i) 
            _delay_ms(10000);
    }
    else if (scan_rate == 3600) {
        // 60 min scan rate
        for (int i = 0; i < 360; ++i) 
            _delay_ms(10000);
    }
    else {
        // default to 1 s
        _delay_ms(1000);
    }
}
