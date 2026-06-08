dmesg | tail -30

#### ESPTOOL
esptool --port /dev/ttyACM0 chip-id
    flash_id
    read_mac

esptool --chip esp32s3 --port /dev/ttyACM0 erase_flash

https://github.com/rtek1000/YD-ESP32-23?utm_source=chatgpt.com

RGB is a WS2812 (NeoPixel) connected to: GPIO48

#### mpremote
mpremote connect /dev/ttyACM0 fs cp main.py :
mpremote connect /dev/ttyACM0 fs rm main.py
mpremote connect /dev/ttyACM0 fs ls

#### INFO 
Chip type:          ESP32-S3 (QFN56) (revision v0.2)
Features:           Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz, Embedded PSRAM 8MB (AP_3v3)
Crystal frequency:  40MHz
MAC:                1c:db:d4:78:f7:e0

Stub flasher running.

Flash Memory Information:
=========================
Manufacturer: 68
Device: 4018
Detected flash size: 16MB
Flash type set in eFuse: quad (4 data lines)
Flash voltage set by eFuse: 3.3V

MAC:                1c:db:d4:78:f7:e0

mpremote cp main.py : && mpremote cp -r src/ : + reset && mpremote repl

