"""
Controlador de LED RGB - CAPA 1: HARDWARE
Abstracción del hardware para control de intensidad mediante PWM
"""

from machine import PWM, Pin
from config import LED_RED_PIN, LED_GREEN_PIN, LED_BLUE_PIN, PWM_FREQUENCY, PWM_PERIOD


class LEDController:
    """
    Controlador de LED RGB usando PWM (Pulse Width Modulation)
    Permite control independiente de intensidad para cada color
    """
    
    def __init__(self):
        """Inicializa los pines PWM para los tres colores"""
        self.pwm_red = PWM(Pin(LED_RED_PIN))
        self.pwm_green = PWM(Pin(LED_GREEN_PIN))
        self.pwm_blue = PWM(Pin(LED_BLUE_PIN))
        
        # Configurar frecuencia y período
        self.pwm_red.freq(PWM_FREQUENCY)
        self.pwm_green.freq(PWM_FREQUENCY)
        self.pwm_blue.freq(PWM_FREQUENCY)
        
        # Valores actuales de duty cycle (0-100)
        self.red_duty = 0
        self.green_duty = 0
        self.blue_duty = 0
        
        # Iniciar apagado
        self.set_color(0, 0, 0)
        
    def set_red(self, duty):
        """
        Establece la intensidad del LED rojo
        
        Args:
            duty (int): Valor de duty cycle 0-99
        """
        duty = max(0, min(99, duty))  # Limitar entre 0-99
        self.red_duty = duty
        # Convertir a rango 0-65535 (16 bits)
        pwm_value = int((duty / 100.0) * 65535)
        self.pwm_red.duty_u16(pwm_value)
        
    def set_green(self, duty):
        """
        Establece la intensidad del LED verde
        
        Args:
            duty (int): Valor de duty cycle 0-99
        """
        duty = max(0, min(99, duty))  # Limitar entre 0-99
        self.green_duty = duty
        # Convertir a rango 0-65535 (16 bits)
        pwm_value = int((duty / 100.0) * 65535)
        self.pwm_green.duty_u16(pwm_value)
        
    def set_blue(self, duty):
        """
        Establece la intensidad del LED azul
        
        Args:
            duty (int): Valor de duty cycle 0-99
        """
        duty = max(0, min(99, duty))  # Limitar entre 0-99
        self.blue_duty = duty
        # Convertir a rango 0-65535 (16 bits)
        pwm_value = int((duty / 100.0) * 65535)
        self.pwm_blue.duty_u16(pwm_value)
        
    def set_color(self, red, green, blue):
        """
        Establece la intensidad de los tres colores simultáneamente
        
        Args:
            red (int): Duty cycle para rojo 0-99
            green (int): Duty cycle para verde 0-99
            blue (int): Duty cycle para azul 0-99
        """
        self.set_red(red)
        self.set_green(green)
        self.set_blue(blue)
        
    def get_color(self):
        """
        Obtiene los valores actuales de duty cycle
        
        Returns:
            tuple: (red_duty, green_duty, blue_duty)
        """
        return (self.red_duty, self.green_duty, self.blue_duty)
    
    def turn_off(self):
        """Apaga todos los LEDs"""
        self.set_color(0, 0, 0)
        
    def turn_on_full(self):
        """Enciende todos los LEDs a máxima intensidad"""
        self.set_color(99, 99, 99)
