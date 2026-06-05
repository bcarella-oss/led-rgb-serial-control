"""
Punto de entrada de la aplicación Python
Ejecutar: python main.py
"""

import sys
import os

# Agregar directorios al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main_app import RGBControlApp

if __name__ == "__main__":
    app = RGBControlApp()
    app.run()
