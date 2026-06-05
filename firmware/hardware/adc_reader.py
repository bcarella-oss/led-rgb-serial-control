"""
Lector de ADC - CAPA 1: HARDWARE
Abstracción para lectura del potenciómetro y conversión a porcentaje
"""

from machine import ADC, Pin
from config import ADC_POT_PIN, ADC_SAMPLES


class ADCReader:
    """
    Lector de ADC (Analog-to-Digital Converter)
    Lee el valor del potenciómetro y lo convierte a porcentaje
    """
    
    def __init__(self):
        """Inicializa el canal ADC"""
        self.adc = ADC(Pin(ADC_POT_PIN))
        
    def read_raw(self):
        """
        Lee el valor crudo del ADC
        
        Returns:
            int: Valor bruto del ADC (0-65535)
        """
        return self.adc.read_u16()
    
    def read_percentage(self):
        """
        Lee el valor del potenciómetro y lo convierte a porcentaje
        
        Returns:
            int: Porcentaje 0-100
        """
        raw_value = self.read_raw()
        # Convertir rango 0-65535 a 0-100
        percentage = int((raw_value / 65535.0) * 100)
        return max(0, min(100, percentage))  # Asegurar rango 0-100
    
    def read_average(self, samples=ADC_SAMPLES):
        """
        Lee múltiples muestras y calcula el promedio
        Reduce ruido en la lectura
        
        Args:
            samples (int): Número de muestras a tomar
            
        Returns:
            int: Porcentaje promedio 0-100
        """
        total = 0
        for _ in range(samples):
            total += self.read_raw()
        
        average_raw = total // samples
        percentage = int((average_raw / 65535.0) * 100)
        return max(0, min(100, percentage))  # Asegurar rango 0-100
