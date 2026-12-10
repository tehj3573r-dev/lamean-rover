# lamean-rover
Robot rover build on a tracked chasis with a Raspberry Pi5 brain.

This build consists of 3 main sections: desktop set up, rover control setup, and rover build.

## Desktop set up
Ubuntu 26.04.1 LTS (Resolute Raccoon) and ROS2 (Lyrical Luth)

## Rover control set up
Raspberry Pi5 8GB with Raspberry Pi OS

## Rover build
An 11v 3S battery distributes power to 3 areas:
1. Pi5 powered by 5v5A module
2. ESP32 and servo motors powered by LM2596
3. Encoder driver and Hall encoder motors powered by XL4015

Build steps:
1. Assemble the parts in the BOM
2. Connect battery to the switch then the in-line fuse (5A) and then to respective distrubtion rails (solder or crimp connectors)
3. Connect your 3 power areas:
   3.1 5v5A module + and - screw terminals to respective distrubtion rails (solder or crimp connectors)
   3.2 LM2596 + and - screw terminals to respective distrubtion rails (solder or crimp connectors)
   3.3 Encoder driver + and - negative screw terminals to XL4015 (solder) and XL4015 to respective distrubtion rails (solder or crimp connectors)
4. Connect the encoder driver terminals 1 and 2 to the encoder motors by JST wires (having determined the correct wiring first).
5. Test everything.
6. Connect the battery, switch on.
7. Test everything again.
8. Plug the Pi5 in to the 5vA power module by USB A to the Pi5's USB C power in.
9. Plug the encoder driver by USB C to a Pi5 USB A (or desktop if testing without the Pi).
10. Load the python test scripts on to your desktop or Pi5 (Raspbery Pi OS), open a terminal and run them - suspend the body of the rover so tracks turn freely in the air.
11. Print the tray, attach all the guts, slide into place and SSH into your Pi5 to pilot remotely using the keyboard script.
