#!/usr/bin/env python3
import time
from RPLCD.i2c import CharLCD
from datetime import datetime

# Initialize LCD (adjust address and cols/rows as needed)
# Use your found I2C address (e.g., 0x27)
lcd = CharLCD(i2c_expander='PCF8574', address=0x27, ports=(7, 6, 4, 5, 0, 1, 2, 3), cols=16, rows=2)

try:
    while True:
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%d-%m-%Y")
        
        lcd.clear() # Clear screen for fresh display
        lcd.cursor_pos = (0, 0) # Line 1
        lcd.write_string(f"Time: {current_time}")
        lcd.cursor_pos = (1, 0) # Line 2
        lcd.write_string(f"Date: {current_date}")
        
        time.sleep(1) # Update every second

except KeyboardInterrupt:
    lcd.clear()
    lcd.write_string("Exiting...")
    time.sleep(1)
    lcd.clear()

