"""
Configuración general de la aplicación
"""

# Puerto serial
DEFAULT_BAUDRATE = 115200
BAUDRATES = [9600, 19200, 38400, 57600, 115200]
DEFAULT_TIMEOUT = 1.0

# Interfaz gráfica
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
WINDOW_TITLE = "Control LED RGB - Comunicación Serial"

# Colores de la interfaz
COLOR_CONNECTED = (0.2, 0.8, 0.2, 1)      # Verde
COLOR_DISCONNECTED = (0.8, 0.2, 0.2, 1)   # Rojo
COLOR_IDLE = (0.5, 0.5, 0.5, 1)           # Gris

# Tiempos
UPDATE_INTERVAL = 0.1  # segundos entre actualizaciones
READ_TIMEOUT = 0.1     # timeout para lecturas
