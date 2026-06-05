"""
Abstracción del Puerto Serial - CAPA 1: HARDWARE (PC)
Wrapper sobre PySerial para facilitar la comunicación
"""

import serial
import serial.tools.list_ports
from config import DEFAULT_TIMEOUT


class SerialPort:
    """
    Abstracción del puerto serial
    Maneja conexión, lectura y escritura
    """
    
    def __init__(self, port=None, baudrate=115200, timeout=DEFAULT_TIMEOUT):
        """
        Inicializa la abstracción del puerto serial
        
        Args:
            port (str): Nombre del puerto (ej: COM3, /dev/ttyUSB0)
            baudrate (int): Velocidad en bauds
            timeout (float): Timeout en segundos
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.serial = None
        self.is_open = False
        
    def connect(self, port, baudrate=None):
        """
        Abre la conexión al puerto serial
        
        Args:
            port (str): Puerto serial
            baudrate (int): Velocidad (opcional, usa la configurada)
            
        Returns:
            bool: True si fue exitoso
        """
        try:
            if baudrate:
                self.baudrate = baudrate
            
            self.serial = serial.Serial(
                port=port,
                baudrate=self.baudrate,
                timeout=self.timeout,
                write_timeout=self.timeout
            )
            
            self.port = port
            self.is_open = True
            print(f"✓ Conectado a {port} @ {self.baudrate} baud")
            return True
            
        except serial.SerialException as e:
            print(f"✗ Error de conexión: {e}")
            self.is_open = False
            return False
    
    def disconnect(self):
        """
        Cierra la conexión del puerto serial
        """
        if self.serial and self.is_open:
            try:
                self.serial.close()
                self.is_open = False
                print("✓ Puerto cerrado")
            except Exception as e:
                print(f"✗ Error al cerrar puerto: {e}")
    
    def write(self, data):
        """
        Escribe datos al puerto serial
        
        Args:
            data (str o bytes): Datos a enviar
            
        Returns:
            bool: True si fue exitoso
        """
        if not self.is_open:
            print("✗ Puerto no está abierto")
            return False
        
        try:
            if isinstance(data, str):
                data = data.encode('utf-8')
            self.serial.write(data)
            return True
        except Exception as e:
            print(f"✗ Error escribiendo: {e}")
            self.is_open = False
            return False
    
    def read(self, size=1024):
        """
        Lee datos del puerto serial
        
        Args:
            size (int): Máximo número de bytes a leer
            
        Returns:
            str: Datos leídos o string vacío
        """
        if not self.is_open:
            return ""
        
        try:
            data = self.serial.read(size)
            return data.decode('utf-8', errors='ignore')
        except Exception as e:
            print(f"✗ Error leyendo: {e}")
            self.is_open = False
            return ""
    
    def read_line(self):
        """
        Lee una línea completa (terminada con newline)
        
        Returns:
            str: Línea leída o string vacío
        """
        if not self.is_open:
            return ""
        
        try:
            line = self.serial.readline()
            return line.decode('utf-8', errors='ignore').strip()
        except Exception as e:
            print(f"✗ Error leyendo línea: {e}")
            self.is_open = False
            return ""
    
    def in_waiting(self):
        """
        Verifica cuántos bytes están esperando ser leídos
        
        Returns:
            int: Número de bytes en el buffer
        """
        if not self.is_open:
            return 0
        return self.serial.in_waiting
    
    @staticmethod
    def get_available_ports():
        """
        Obtiene lista de puertos seriales disponibles
        
        Returns:
            list: Lista de tuplas (puerto, descripción)
        """
        ports = []
        for port in serial.tools.list_ports.comports():
            ports.append((port.device, port.description))
        return ports
    
    @staticmethod
    def get_port_names():
        """
        Obtiene solo los nombres de los puertos disponibles
        
        Returns:
            list: Lista de nombres de puertos
        """
        ports = []
        for port in serial.tools.list_ports.comports():
            ports.append(port.device)
        return ports
