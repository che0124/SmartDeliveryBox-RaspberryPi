# Smart Delivery Box · Raspberry Pi controller

The hardware service for [SmartDeliveryBox](https://github.com/che0124/SmartDeliveryBox-IoT-final-proj). Flask receives lock commands and displays the result on a 16×2 I²C LCD.

## Hardware and startup

Check the relay connection against BCM GPIO 14 in [lock_control.py](lock_control.py). The LCD uses a PCF8574 at address 0x27 on bus 1. Enable I²C and install the Python packages in a Raspberry Pi environment with GPIO access.

```sh
python -m pip install -r requirements.txt
python app.py
```

The development service listens on port 5001 on all interfaces. Keep it on an isolated test network. The routes do not authenticate callers. Disconnect the physical actuator for software checks.

## API behavior

POST /lock and POST /unlock return a JSON message with HTTP 200 when the driver call completes and HTTP 500 on driver failure. A successful call does not confirm the physical position of the lock. The LCD is a separate status indicator.
