"""
Lector de Botón - CAPA 1: HARDWARE
Abstracción para lectura del estado del pulsador con debounce
"""

from machine import Pin
from config import BUTTON_PIN, BUTTON_DEBOUNCE
import time


class ButtonReader:
    """
    Lector de botón/pulsador digital
    Incluye debounce para evitar lecturas erráticas
    """
    
    def __init__(self, debounce_ms=BUTTON_DEBOUNCE):
        """
        Inicializa el botón
        
        Args:
            debounce_ms (int): Tiempo de debounce en milisegundos
        """
        self.pin = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
        self.debounce_ms = debounce_ms
        self.last_state = 0  # Estado anterior
        self.last_change_time = 0  # Tiempo del último cambio
        
    def read_raw(self):
        """
        Lee el estado crudo del botón
        
        Returns:
            int: 0 si presionado, 1 si suelto (PULL_UP activo)
        """
        return self.pin.value()
    
    def read_debounced(self):
        """
        Lee el estado del botón con debounce
        Solo registra cambios después del tiempo de debounce
        
        Returns:
            int: 0 si presionado, 1 si suelto
        """
        current_state = self.read_raw()
        current_time = time.ticks_ms()
        
        # Si el estado cambió y pasó el tiempo de debounce
        if current_state != self.last_state:
            if (current_time - self.last_change_time) > self.debounce_ms:
                self.last_state = current_state
                self.last_change_time = current_time
        
        return self.last_state
    
    def is_pressed(self):
        """
        Verifica si el botón está presionado
        
        Returns:
            bool: True si presionado, False si suelto
        """
        # Con PULL_UP: 0 = presionado, 1 = suelto
        return self.read_debounced() == 0
    
    def get_state(self):
        """
        Obtiene el estado del botón en formato de protocolo
        
        Returns:
            int: 1 si presionado, 0 si suelto
        """
        return 1 if self.is_pressed() else 0
