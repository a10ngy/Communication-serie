from machine import Pin, PWM
import time

# Configuration du signal PWM sur la broche 15
pwm = PWM(Pin(15))
pwm.freq(1000)       # Fréquence : 1 kHz
pwm.duty_u16(32768)  # Rapport cyclique (50%)

print("Signal PWM généré à 1 kHz, 50% de cycle utile")

# Test : variation du rapport cyclique toutes les 2 secondes
for duty in range(10000, 60000, 10000):
    pwm.duty_u16(duty)
    print("Cycle utile :", duty)
    time.sleep(2)
