"""
Punto de entrada del firmware para Raspberry Pi Pico 2
Ejecutar este archivo al iniciar la Pico
"""

from app.main_app import FirmwareApp

if __name__ == "__main__":
    app = FirmwareApp()
    app.run()
