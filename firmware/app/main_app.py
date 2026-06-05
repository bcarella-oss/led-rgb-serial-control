"""
Aplicación Principal Firmware - CAPA 3: APLICACIÓN
Lógica principal que integra hardware, drivers y protocolo
"""

import time
from hardware.led_controller import LEDController
from hardware.adc_reader import ADCReader
from hardware.button_reader import ButtonReader
from drivers.uart_driver import UARTDriver
from drivers.protocol_parser import ProtocolParser
from config import TELEMETRY_INTERVAL


class FirmwareApp:
    """
    Aplicación principal del firmware
    Coordina la comunicación serial y el control de componentes
    """
    
    def __init__(self):
        """Inicializa todos los componentes"""
        print("Inicializando componentes...")
        
        self.led_controller = LEDController()
        self.adc_reader = ADCReader()
        self.button_reader = ButtonReader()
        self.uart = UARTDriver()
        
        self.last_telemetry_time = 0
        self.command_buffer = ""
        
        print("✓ Firmware inicializado correctamente")
    
    def process_command(self, command):
        """
        Procesa un comando recibido del PC
        
        Args:
            command (str): Comando a procesar
            
        Returns:
            bool: True si fue procesado exitosamente
        """
        parsed = ProtocolParser.parse_command(command)
        
        if parsed is None:
            print(f"✗ Comando inválido: {command}")
            return False
        
        # Aplicar valores de color
        self.led_controller.set_color(
            parsed['red'],
            parsed['green'],
            parsed['blue']
        )
        
        print(f"✓ Color actualizado: R={parsed['red']} G={parsed['green']} B={parsed['blue']}")
        return True
    
    def send_telemetry(self):
        """
        Envía telemetría al PC si ha pasado el intervalo
        """
        current_time = time.ticks_ms()
        
        if (current_time - self.last_telemetry_time) >= TELEMETRY_INTERVAL:
            button_state = self.button_reader.get_state()
            pot_value = self.adc_reader.read_average()
            
            telemetry = ProtocolParser.build_telemetry(button_state, pot_value)
            self.uart.send(telemetry + "\n")
            
            self.last_telemetry_time = current_time
    
    def read_commands(self):
        """
        Lee y procesa comandos disponibles del puerto serial
        """
        if self.uart.is_data_available():
            data = self.uart.read()
            
            try:
                self.command_buffer += data.decode('utf-8', errors='ignore')
            except:
                return
            
            # Buscar comandos completos (terminados con #)
            while '#' in self.command_buffer:
                command, self.command_buffer = self.command_buffer.split('#', 1)
                command += '#'  # Restaurar el terminador
                
                self.process_command(command)
    
    def run(self):
        """
        Bucle principal de la aplicación
        """
        print("Iniciando bucle principal...")
        
        try:
            while True:
                # Leer y procesar comandos
                self.read_commands()
                
                # Enviar telemetría periódicamente
                self.send_telemetry()
                
                # Pequeña pausa para no saturar
                time.sleep(0.01)
                
        except KeyboardInterrupt:
            print("\n✓ Firmware detenido")
            self.led_controller.turn_off()


# Punto de entrada
if __name__ == "__main__":
    app = FirmwareApp()
    app.run()
