"""
Configuración de pines y parámetros para Raspberry Pi Pico 2
"""

# Configuración de pines GPIO para LEDs RGB
LED_RED_PIN = 15      # GP15 - Control PWM para LED Rojo
LED_GREEN_PIN = 14    # GP14 - Control PWM para LED Verde
LED_BLUE_PIN = 13     # GP13 - Control PWM para LED Azul

# Configuración de ADC (Potenciómetro)
ADC_POT_PIN = 26      # GP26/ADC0 - Entrada analógica del potenciómetro

# Configuración de GPIO (Botón/Pulsador)
BUTTON_PIN = 11       # GP11 - Entrada digital del pulsador

# Configuración PWM
PWM_FREQUENCY = 1000  # Frecuencia en Hz
PWM_PERIOD = 100      # Período para duty cycle 0-100

# Configuración UART (Serial)
UART_ID = 0           # UART0
UART_TX_PIN = 0       # GP0 - TX (transmisión)
UART_RX_PIN = 1       # GP1 - RX (recepción)
UART_BAUDRATE = 115200  # Velocidad en bauds

# Configuración de telemetría
TELEMETRY_INTERVAL = 500  # Milisegundos entre envíos de telemetría
ADC_SAMPLES = 10       # Número de muestras para promediar ADC

# Tiempos de débounce
BUTTON_DEBOUNCE = 20   # Milisegundos para debounce del botón
