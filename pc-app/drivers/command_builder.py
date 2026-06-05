"""
Constructor de Comandos - CAPA 2: DRIVERS (PC)
Facilita la construcción de comandos complejos
"""

from drivers.protocol import ProtocolParser


class CommandBuilder:
    """
    Constructor de comandos para simplificar la interfaz
    """
    
    @staticmethod
    def color_command(red, green, blue):
        """
        Crea un comando de color RGB
        
        Args:
            red (int): 0-99
            green (int): 0-99
            blue (int): 0-99
            
        Returns:
            str: Comando formateado
        """
        return ProtocolParser.build_command(red, green, blue)
    
    @staticmethod
    def turn_off():
        """
        Apaga todos los LEDs
        
        Returns:
            str: Comando formateado
        """
        return ProtocolParser.build_command(0, 0, 0)
    
    @staticmethod
    def turn_on_full():
        """
        Enciende todos los LEDs a máxima intensidad
        
        Returns:
            str: Comando formateado
        """
        return ProtocolParser.build_command(99, 99, 99)
    
    @staticmethod
    def set_red(value):
        """
        Controla solo el LED rojo
        
        Args:
            value (int): 0-99
            
        Returns:
            str: Comando formateado
        """
        return ProtocolParser.build_command(value, 0, 0)
    
    @staticmethod
    def set_green(value):
        """
        Controla solo el LED verde
        
        Args:
            value (int): 0-99
            
        Returns:
            str: Comando formateado
        """
        return ProtocolParser.build_command(0, value, 0)
    
    @staticmethod
    def set_blue(value):
        """
        Controla solo el LED azul
        
        Args:
            value (int): 0-99
            
        Returns:
            str: Comando formateado
        """
        return ProtocolParser.build_command(0, 0, value)
