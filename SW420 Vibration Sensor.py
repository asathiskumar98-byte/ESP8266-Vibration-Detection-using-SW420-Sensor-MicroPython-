import machine
#GPIO2 = LED1
#GPIO0 = SW420 Vibration Sensor
led = machine.Pin(2,machine.Pin.OUT)
sw420 = machine.Pin(0,machine.Pin.IN)

while True:
    if(sw420.value() == 1):
        led.value(0)
    else:
        led.value(1)
