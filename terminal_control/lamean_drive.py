
import serial
import time

PORT = '/dev/ttyUSB0'
BAUD = 115200
SPEED = 100
RUN_TIME = 2

ser = None

try:
    ser = serial.Serial(PORT, BAUD, timeout=0.1)
    time.sleep(0.5)
    ser.reset_input_buffer()

    # Enable encoder feedback
    ser.write(b"$upload:1,0,0#")
    ser.flush()
    time.sleep(0.2)

    print("\nLAMEAN DRIVE TEST")
    print("-----------------")
    print("Right track: forward")
    print("Left track:  forward")
    print(f"Speed: {SPEED}")
    print(f"Duration: {RUN_TIME} seconds\n")

    # Mirrored motors: opposite electrical directions
    command = f"$spd:{-SPEED},{SPEED},0,0#"
    ser.write(command.encode())
    ser.flush()

    start = time.time()

    while time.time() - start < RUN_TIME:
        line = ser.readline()
        if line:
            print(line.decode(errors="replace").strip())

finally:
    if ser is not None:
        print("\nStopping all motors...")
        try:
            ser.write(b"$spd:0,0,0,0#")
            ser.flush()
            time.sleep(0.2)
        finally:
            ser.close()

    print("Lamean drive test complete.")
