"""
Driver UART - CAPA 2: DRIVERS
Abstracción de la comunicación serial UART
"""

from machine import UART, Pin
from config import UART_ID, UART_TX_PIN, UART_RX_PIN, UART_BAUDRATE


class UARTDriver:
    """
    Driver de comunicación UART serial
    Maneja transmisión y recepción de datos
    """
    
    def __init__(self):
        """Inicializa la UART"""
        self.uart = UART(UART_ID, baudrate=UART_BAUDRATE, 
                         tx=Pin(UART_TX_PIN), rx=Pin(UART_RX_PIN))
        
    def send(self, data):
        """
        Envía datos por UART
        
        Args:
            data (str o bytes): Datos a enviar
        """
        if isinstance(data, str):
            data = data.encode('utf-8')
        self.uart.write(data)
    
    def read(self):
        """
        Lee datos disponibles en el buffer UART
        
        Returns:
            bytes: Datos recibidos o b'' si no hay datos
        """
        if self.uart.any():
            return self.uart.read()
        return b''
    
    def read_line(self):
        """
        Lee una línea completa (terminada con newline)
        
        Returns:
            str: Línea leída o None si no hay datos completos
        """
        if self.uart.any():
            data = self.uart.read()
            return data.decode('utf-8', errors='ignore')
        return None
    
    def is_data_available(self):
        """
        Verifica si hay datos disponibles para leer
        
        Returns:
            bool: True si hay datos en el buffer
        """
        return self.uart.any() > 0
