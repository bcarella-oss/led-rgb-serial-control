"""
Pantalla de Conexión - CAPA 3: APLICACIÓN (PC)
PopUp para seleccionar puerto y baud rate
"""

from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.label import Label

from hardware.serial_port import SerialPort
from config import BAUDRATES


class ConnectionScreen(Popup):
    """
    PopUp de conexión con selección de puerto y baud rate
    Flujo: Seleccionar Puerto → Seleccionar Baud Rate → Conectar
    """
    
    def __init__(self, on_connect_callback, **kwargs):
        """
        Inicializa la pantalla de conexión
        
        Args:
            on_connect_callback: Función a llamar cuando se conecte
        """
        super().__init__(**kwargs)
        
        self.title = "Conectar a Dispositivo"
        self.size_hint = (0.9, 0.9)
        self.on_connect_callback = on_connect_callback
        
        self.selected_port = None
        self.selected_baudrate = 115200
        
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Sección 1: Seleccionar Puerto
        port_section = BoxLayout(orientation='vertical', size_hint_y=0.5)
        port_section.add_widget(Label(text="Puerto Serial:", size_hint_y=0.2))
        
        # Obtener puertos disponibles
        available_ports = SerialPort.get_port_names()
        if not available_ports:
            available_ports = ['No hay puertos disponibles']
        
        self.port_spinner = Spinner(
            text=available_ports[0] if available_ports else 'N/A',
            values=available_ports,
            size_hint_y=0.8
        )
        port_section.add_widget(self.port_spinner)
        
        # Sección 2: Seleccionar Baud Rate
        baud_section = BoxLayout(orientation='vertical', size_hint_y=0.5)
        baud_section.add_widget(Label(text="Velocidad (Baud Rate):", size_hint_y=0.2))
        
        baud_values = [str(b) for b in BAUDRATES]
        self.baud_spinner = Spinner(
            text=str(BAUDRATES[4]),  # 115200 por defecto
            values=baud_values,
            size_hint_y=0.8
        )
        baud_section.add_widget(self.baud_spinner)
        
        main_layout.add_widget(port_section)
        main_layout.add_widget(baud_section)
        
        # Botones
        button_layout = GridLayout(cols=2, size_hint_y=0.15, spacing=5)
        
        connect_btn = Button(text="Conectar")
        connect_btn.bind(on_press=self.on_connect_pressed)
        button_layout.add_widget(connect_btn)
        
        cancel_btn = Button(text="Cancelar")
        cancel_btn.bind(on_press=self.dismiss)
        button_layout.add_widget(cancel_btn)
        
        main_layout.add_widget(button_layout)
        
        self.content = main_layout
    
    def on_connect_pressed(self, instance):
        """Maneja el evento de presionar el botón Conectar"""
        self.selected_port = self.port_spinner.text
        self.selected_baudrate = int(self.baud_spinner.text)
        
        # Llamar callback
        if self.on_connect_callback:
            self.on_connect_callback(self.selected_port, self.selected_baudrate)
        
        self.dismiss()
