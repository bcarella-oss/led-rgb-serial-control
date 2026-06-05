"""
Protocolos de Comunicación - CAPA 2: DRIVERS (PC)
Define los protocolos para comunicación con el microcontrolador
"""


class ProtocolParser:
    """
    Parser del protocolo de comunicación serial
    
    Formato enviado (PC→Pico): $RXXGXXBXX#
    Formato recibido (Pico→PC): $PXVXXX#
    """
    
    START_BYTE = '$'
    END_BYTE = '#'
    
    @staticmethod
    def build_command(red, green, blue):
        """
        Construye un comando de control RGB
        
        Args:
            red (int): Valor 0-99
            green (int): Valor 0-99
            blue (int): Valor 0-99
            
        Returns:
            str: Comando formateado
            
        Ejemplo:
            (50, 75, 100) -> "$R50G75B100#"
        """
        # Validar y limitar rangos
        red = max(0, min(99, int(red)))
        green = max(0, min(99, int(green)))
        blue = max(0, min(99, int(blue)))
        
        command = "{}R{:02d}G{:02d}B{:02d}{}".format(
            ProtocolParser.START_BYTE,
            red,
            green,
            blue,
            ProtocolParser.END_BYTE
        )
        
        return command
    
    @staticmethod
    def parse_telemetry(frame):
        """
        Parsea una trama de telemetría recibida
        
        Args:
            frame (str): Trama a parsear
            
        Returns:
            dict: {'button': int, 'potentiometer': int} o None
            
        Ejemplo:
            "$P1V075#" -> {'button': 1, 'potentiometer': 75}
        """
        if not frame:
            return None
        
        # Validar inicio y fin
        if frame[0] != ProtocolParser.START_BYTE or frame[-1] != ProtocolParser.END_BYTE:
            return None
        
        # Remover caracteres de control
        data = frame[1:-1]
        
        try:
            result = {}
            i = 0
            
            while i < len(data):
                prefix = data[i]
                i += 1
                
                if prefix == 'P':  # Pulsador
                    if i < len(data):
                        result['button'] = int(data[i])
                        i += 1
                        
                elif prefix == 'V':  # Valor del potenciómetro
                    if i + 2 < len(data):
                        result['potentiometer'] = int(data[i:i+3])
                        i += 3
            
            # Validar que tenemos ambos valores
            if 'button' in result and 'potentiometer' in result:
                return result
                
        except ValueError:
            pass
        
        return None
