"""
Parser de Protocolo - CAPA 2: DRIVERS
Parsea y valida los comandos del protocolo serial
"""


class ProtocolParser:
    """
    Parser del protocolo de comunicación
    
    Formato recibido (PC→Pico): $RXXGXXBXX#
    Donde XX es valor 00-99
    
    Formato a enviar (Pico→PC): $PXVXXX#
    Donde X es estado, XXX es porcentaje 000-100
    """
    
    # Caracteres de control
    START_BYTE = '$'
    END_BYTE = '#'
    
    # Comandos
    CMD_RED = 'R'
    CMD_GREEN = 'G'
    CMD_BLUE = 'B'
    CMD_BUTTON = 'P'
    CMD_POTENTIOMETER = 'V'
    
    @staticmethod
    def parse_command(data):
        """
        Parsea un comando recibido del PC
        
        Args:
            data (str): String con el comando
            
        Returns:
            dict: Diccionario con los valores parseados o None si es inválido
            
        Ejemplo:
            "$R50G75B100#" -> {'red': 50, 'green': 75, 'blue': 100}
        """
        if not data:
            return None
        
        # Validar inicio y fin
        if data[0] != ProtocolParser.START_BYTE or data[-1] != ProtocolParser.END_BYTE:
            return None
        
        # Remover caracteres de control
        command = data[1:-1]
        
        result = {}
        i = 0
        
        while i < len(command):
            # Leer comando (1 carácter)
            if i >= len(command):
                break
                
            cmd = command[i]
            i += 1
            
            # Leer valores (2 dígitos)
            if i + 1 >= len(command):
                return None  # Formato inválido
            
            try:
                value = int(command[i:i+2])
            except ValueError:
                return None  # Dígitos inválidos
            
            # Mapear comando a valor
            if cmd == ProtocolParser.CMD_RED:
                result['red'] = value
            elif cmd == ProtocolParser.CMD_GREEN:
                result['green'] = value
            elif cmd == ProtocolParser.CMD_BLUE:
                result['blue'] = value
            else:
                return None  # Comando desconocido
            
            i += 2
        
        # Validar que todos los colores estén presentes
        if not all(k in result for k in ['red', 'green', 'blue']):
            return None
        
        # Validar rangos (0-99)
        for key in result:
            if not (0 <= result[key] <= 99):
                return None
        
        return result
    
    @staticmethod
    def build_telemetry(button_state, pot_value):
        """
        Construye una trama de telemetría para enviar al PC
        
        Args:
            button_state (int): 0 suelto, 1 presionado
            pot_value (int): Valor del potenciómetro 0-100
            
        Returns:
            str: String con la trama formateada
            
        Ejemplo:
            (1, 75) -> "$P1V075#"
        """
        # Validar rangos
        button_state = 1 if button_state else 0
        pot_value = max(0, min(100, pot_value))
        
        # Formatear: $PXVXXX#
        telemetry = "{}{}{}{:03d}{}".format(
            ProtocolParser.START_BYTE,
            ProtocolParser.CMD_BUTTON,
            button_state,
            ProtocolParser.CMD_POTENTIOMETER,
            pot_value,
            ProtocolParser.END_BYTE
        )
        
        return telemetry
    
    @staticmethod
    def is_valid_command(data):
        """
        Verifica si un comando es válido
        
        Args:
            data (str): String con el comando
            
        Returns:
            bool: True si es válido
        """
        return ProtocolParser.parse_command(data) is not None
