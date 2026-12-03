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
