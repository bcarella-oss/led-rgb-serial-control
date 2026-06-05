"""
Pantalla de Control - CAPA 3: APLICACIÓN (PC)
Pantalla principal con controles para LED RGB, botón y ADC
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.slider import Slider
from kivy.uix.checkbox import CheckBox
from kivy.uix.progressbar import ProgressBar

from drivers.command_builder import CommandBuilder


class ControlScreen(BoxLayout):
    """
    Pantalla principal de control del LED RGB
    """
    
    def __init__(self, serial_driver, **kwargs):
        """
        Inicializa la pantalla de control
        
        Args:
            serial_driver: Instancia del SerialDriver
        """
        super().__init__(**kwargs)
        
        self.serial_driver = serial_driver
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10
        
        # Estado actual
        self.red_value = 0
        self.green_value = 0
        self.blue_value = 0
        self.button_state = False
        self.potentiometer_value = 0
        
        # Crear interfaz
        self.create_ui()
    
    def create_ui(self):
        """Crea la interfaz gráfica"""
        
        # Sección 1: Control de LED Rojo
        red_section = self.create_color_section("Rojo (R)", self.on_red_change)
        self.add_widget(red_section)
        
        # Sección 2: Control de LED Verde
        green_section = self.create_color_section("Verde (G)", self.on_green_change)
        self.add_widget(green_section)
        
        # Sección 3: Control de LED Azul
        blue_section = self.create_color_section("Azul (B)", self.on_blue_change)
        self.add_widget(blue_section)
        
        # Sección 4: Botones de acción
        action_section = GridLayout(cols=3, size_hint_y=0.15, spacing=5)
        
        off_btn = Button(text="Apagar Todo")
        off_btn.bind(on_press=self.on_turn_off)
        action_section.add_widget(off_btn)
        
        full_btn = Button(text="Encender Todo")
        full_btn.bind(on_press=self.on_turn_on_full)
        action_section.add_widget(full_btn)
        
        refresh_btn = Button(text="Actualizar")
        refresh_btn.bind(on_press=self.on_refresh)
        action_section.add_widget(refresh_btn)
        
        self.add_widget(action_section)
        
        # Sección 5: Estado del Pulsador
        button_section = BoxLayout(orientation='horizontal', size_hint_y=0.1, spacing=5)
        button_section.add_widget(Label(text="Pulsador:", size_hint_x=0.3))
        self.button_checkbox = CheckBox(size_hint_x=0.2, disabled=True)
        button_section.add_widget(self.button_checkbox)
        self.button_label = Label(text="Suelto", size_hint_x=0.5)
        button_section.add_widget(self.button_label)
        
        self.add_widget(button_section)
        
        # Sección 6: Potenciómetro
        pot_section = BoxLayout(orientation='vertical', size_hint_y=0.1, spacing=5)
        self.pot_label = Label(text="Potenciómetro: 0%", size_hint_y=0.3)
        pot_section.add_widget(self.pot_label)
        self.pot_progress = ProgressBar(max=100, value=0, size_hint_y=0.7)
        pot_section.add_widget(self.pot_progress)
        
        self.add_widget(pot_section)
    
    def create_color_section(self, label_text, callback):
        """
        Crea una sección de control de color
        
        Args:
            label_text (str): Etiqueta del color
            callback: Función a llamar al cambiar el slider
            
        Returns:
            BoxLayout: Sección completa
        """
        section = BoxLayout(orientation='horizontal', size_hint_y=0.2, spacing=5)
        
        section.add_widget(Label(text=label_text, size_hint_x=0.15))
        
        slider = Slider(min=0, max=99, value=0, size_hint_x=0.7)
        slider.bind(value=callback)
        section.add_widget(slider)
        
        value_label = Label(text="0", size_hint_x=0.15)
        slider.value_label = value_label
        section.add_widget(value_label)
        
        return section
    
    def on_red_change(self, instance, value):
        """Callback cuando cambia el slider de Rojo"""
        self.red_value = int(value)
        instance.value_label.text = str(self.red_value)
        self.send_color_command()
    
    def on_green_change(self, instance, value):
        """Callback cuando cambia el slider de Verde"""
        self.green_value = int(value)
        instance.value_label.text = str(self.green_value)
        self.send_color_command()
    
    def on_blue_change(self, instance, value):
        """Callback cuando cambia el slider de Azul"""
        self.blue_value = int(value)
        instance.value_label.text = str(self.blue_value)
        self.send_color_command()
    
    def send_color_command(self):
        """Envía comando de color al microcontrolador"""
        if self.serial_driver.serial.is_open:
            self.serial_driver.send_command(
                self.red_value,
                self.green_value,
                self.blue_value
            )
    
    def on_turn_off(self, instance):
        """Apaga todos los LEDs"""
        if self.serial_driver.serial.is_open:
            self.serial_driver.serial.write(CommandBuilder.turn_off() + "\n")
    
    def on_turn_on_full(self, instance):
        """Enciende todos los LEDs a máxima intensidad"""
        if self.serial_driver.serial.is_open:
            self.serial_driver.serial.write(CommandBuilder.turn_on_full() + "\n")
    
    def on_refresh(self, instance):
        """Refresca la interfaz"""
        pass
    
    def update_telemetry(self, telemetry):
        """
        Actualiza la interfaz con telemetría recibida
        
        Args:
            telemetry (dict): {'button': int, 'potentiometer': int}
        """
        if telemetry:
            # Actualizar botón
            button_state = telemetry.get('button', 0) == 1
            self.button_checkbox.active = button_state
            self.button_label.text = "Presionado" if button_state else "Suelto"
            
            # Actualizar potenciómetro
            pot_value = telemetry.get('potentiometer', 0)
            self.pot_progress.value = pot_value
            self.pot_label.text = f"Potenciómetro: {pot_value}%"
