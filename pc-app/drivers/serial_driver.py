"""
Driver Serial - CAPA 2: DRIVERS (PC)
Maneja la comunicación bidireccional con el microcontrolador
"""

import threading
import time
from queue import Queue
from hardware.serial_port import SerialPort
from drivers.protocol import ProtocolParser


class SerialDriver:
    """
    Driver de comunicación serial
    Maneja envío y recepción de comandos de manera asincrónica
    """
    
    def __init__(self):
        """Inicializa el driver"""
        self.serial = SerialPort()
        self.is_running = False
        self.read_thread = None
        
        # Colas para comunicación
        self.command_queue = Queue()  # Comandos a enviar
        self.telemetry_queue = Queue()  # Telemetría recibida
        
        # Buffer de lectura
        self.read_buffer = ""
        
    def connect(self, port, baudrate):
        """
        Conecta al puerto serial
        
        Args:
            port (str): Puerto serial
            baudrate (int): Velocidad en bauds
            
        Returns:
            bool: True si fue exitoso
        """
        if self.serial.connect(port, baudrate):
            self.is_running = True
            self.read_thread = threading.Thread(target=self._read_loop, daemon=True)
            self.read_thread.start()
            return True
        return False
    
    def disconnect(self):
        """Desconecta del puerto serial"""
        self.is_running = False
        self.serial.disconnect()
        
        # Esperar a que el thread se cierre
        if self.read_thread and self.read_thread.is_alive():
            self.read_thread.join(timeout=1.0)
    
    def send_command(self, red, green, blue):
        """
        Envía comando de control de color RGB
        
        Args:
            red (int): Valor 0-99
            green (int): Valor 0-99
            blue (int): Valor 0-99
        """
        command = ProtocolParser.build_command(red, green, blue)
        self.serial.write(command + "\n")
    
    def get_telemetry(self):
        """
        Obtiene telemetría recibida
        
        Returns:
            dict: {'button': int, 'potentiometer': int} o None
        """
        try:
            return self.telemetry_queue.get_nowait()
        except:
            return None
    
    def _read_loop(self):
        """
        Loop de lectura que corre en thread separado
        """
        while self.is_running:
            try:
                data = self.serial.read(1024)
                
                if data:
                    self.read_buffer += data
                    
                    # Procesar tramas completas
                    while '#' in self.read_buffer:
                        frame, self.read_buffer = self.read_buffer.split('#', 1)
                        frame += '#'
                        
                        telemetry = ProtocolParser.parse_telemetry(frame)
                        if telemetry:
                            self.telemetry_queue.put(telemetry)
                
                time.sleep(0.01)
                
            except Exception as e:
                print(f"Error en read_loop: {e}")
                break
