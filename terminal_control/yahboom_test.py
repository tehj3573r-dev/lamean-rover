import serial
import time

ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.1)
time.sleep(1)
ser.reset_input_buffer()

try:
    # Start encoder reporting
    ser.write(b"$upload:1,0,0#")
    ser.flush()
    time.sleep(0.2)

    print("M1 running at speed 100 for 2 seconds")

    # Start M1
    ser.write(b"$spd:100,100,0,0#")
    ser.flush()

    start = time.time()

    while time.time() - start < 2:
        line = ser.readline()
        if line:
            print(line.decode(errors="replace").strip())

finally:
    print("Stopping motors")
    ser.write(b"$spd:0,0,0,0#")
    ser.flush()
    time.sleep(0.2)
    ser.close()

print("Test complete")
