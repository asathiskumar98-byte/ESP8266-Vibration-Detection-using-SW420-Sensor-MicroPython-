# ⚡ ESP8266 Vibration Detection using SW420 Sensor (MicroPython)

This project demonstrates how to detect **vibration or movement** using the **SW420 vibration sensor** and control an **LED indicator** on the **ESP8266**.  
When vibration is detected, the LED turns **ON**, providing a simple and visual alert system.

---

## 🧠 Project Overview

| Component | Description |
|------------|-------------|
| **Board** | ESP8266 |
| **Sensor** | SW420 Vibration Sensor |
| **IDE** | Thonny IDE |
| **Language** | MicroPython |
| **USB Driver** | Silicon Labs CP210x USB to UART Bridge |
| **LED Pin** | GPIO2 |
| **Sensor Pin** | GPIO0 |

---

## ⚙️ Requirements

- ESP8266 board (NodeMCU or compatible)  
- SW420 vibration sensor module  
- 1 LED + 220Ω resistor  
- Micro USB cable  
- [Thonny IDE](https://thonny.org/)  
- [CP210x USB Driver](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers)  
- MicroPython firmware flashed on ESP8266  

---

## 🧩 Circuit Connections

| ESP8266 Pin | Component | Description |
|--------------|------------|--------------|
| GPIO2 | LED | Output indicator |
| GPIO0 | SW420 Sensor | Digital signal input |
| 3.3V | SW420 VCC | Power supply |
| GND | LED (-) & SW420 GND | Common ground |

💡 **Tip:** The SW420 module outputs a **digital HIGH (1)** when vibration is detected, and **LOW (0)** when idle.

---

## 💻 Code

```python
import machine

# GPIO2 = LED1
# GPIO0 = SW420 Vibration Sensor

led = machine.Pin(2, machine.Pin.OUT)
sw420 = machine.Pin(0, machine.Pin.IN)

while True:
    if sw420.value() == 1:   # Vibration detected
        led.value(0)         # Turn ON LED
    else:                    # No vibration
        led.value(1)         # Turn OFF LED
