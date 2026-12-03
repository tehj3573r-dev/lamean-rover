
import serial
import time
import curses

PORT = "/dev/ttyUSB0"
BAUD = 115200
SPEED = 80

ser = None


def drive(right, left):
    # Convert physical track directions to Yahboom motor directions
    m1 = -right
    m2 = left

    command = f"$spd:{m1},{m2},0,0#"
    ser.write(command.encode())
    ser.flush()


def stop():
    drive(0, 0)


def controller(screen):
    curses.curs_set(0)
    screen.nodelay(True)

    movement = "STOPPED"

    screen.timeout(50)

    while True:
        screen.erase()
        screen.addstr(0, 2, "================================")
        screen.addstr(1, 8, "LAMEAN CONTROL")
        screen.addstr(2, 2, "================================")
        screen.addstr(4, 4, "W  - Forward")
        screen.addstr(5, 4, "S  - Reverse")
        screen.addstr(6, 4, "A  - Pivot left")
        screen.addstr(7, 4, "D  - Pivot right")
        screen.addstr(8, 4, "SPACE - Stop")
        screen.addstr(9, 4, "Q  - Quit")
        screen.addstr(11, 4, f"Speed: {SPEED}")
        screen.addstr(12, 4, f"Status: {movement}")
        screen.refresh()

        key = screen.getch()

        if key == -1:
            continue

        if key in (ord('w'), ord('W')):
            drive(SPEED, SPEED)
            movement = "FORWARD"

        elif key in (ord('s'), ord('S')):
            drive(-SPEED, -SPEED)
            movement = "REVERSE"

        elif key in (ord('a'), ord('A')):
            drive(SPEED, -SPEED)
            movement = "PIVOT LEFT"

        elif key in (ord('d'), ord('D')):
            drive(-SPEED, SPEED)
            movement = "PIVOT RIGHT"

        elif key == ord(' '):
            stop()
            movement = "STOPPED"

        elif key in (ord('q'), ord('Q')):
            stop()
            break


try:
    print("Connecting to Lamean...")
    ser = serial.Serial(PORT, BAUD, timeout=0.1)
    time.sleep(0.5)
    ser.reset_input_buffer()

    print("Controller connected.")
    print("Starting keyboard control...")

    curses.wrapper(controller)

except KeyboardInterrupt:
    print("\nEmergency keyboard exit.")

finally:
    if ser is not None and ser.is_open:
        print("Stopping motors...")
        try:
            stop()
            time.sleep(0.2)
        finally:
            ser.close()

    print("Lamean disconnected.")
