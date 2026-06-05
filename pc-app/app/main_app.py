"""
Aplicación Principal Kivy - CAPA 3: APLICACIÓN (PC)
Punto de entrada de la interfaz gráfica
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.clock import Clock

from config import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE, COLOR_CONNECTED, COLOR_DISCONNECTED, UPDATE_INTERVAL
from drivers.serial_driver import SerialDriver
from screens.connection_screen import ConnectionScreen
from screens.control_screen import ControlScreen


class RGBControlApp(App):
    """
    Aplicación principal de Kivy para control de LED RGB
    """
    
    def __init__(self, **kwargs):
        """Inicializa la aplicación"""
        super().__init__(**kwargs)
        
        self.title = WINDOW_TITLE
        Window.size = (WINDOW_WIDTH, WINDOW_HEIGHT)
        
        # Serial driver
        self.serial_driver = SerialDriver()
        
        # Pantallas
        self.connection_screen = None
        self.control_screen = None
        
        # Estado
        self.is_connected = False
        
    def build(self):
        """Construye la interfaz principal"""
        
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Barra superior con estado y botón de conexión
        top_bar = BoxLayout(size_hint_y=0.1, spacing=10)
        
        # Etiqueta de estado
        self.status_label = Label(text="Desconectado", size_hint_x=0.7)
        top_bar.add_widget(self.status_label)
        
        # Botón de conexión
        self.connect_btn = Button(text="Conectar", size_hint_x=0.3)
        self.connect_btn.bind(on_press=self.on_connect_button_pressed)
        top_bar.add_widget(self.connect_btn)
        
        main_layout.add_widget(top_bar)
        
        # Pantalla de control
        self.control_screen = ControlScreen(self.serial_driver, size_hint_y=0.9)
        main_layout.add_widget(self.control_screen)
        
        # Programar actualización periódica
        Clock.schedule_interval(self.update_ui, UPDATE_INTERVAL)
        
        return main_layout
    
    def on_connect_button_pressed(self, instance):
        """Maneja el evento del botón Conectar"""
        if self.is_connected:
            # Desconectar
            self.serial_driver.disconnect()
            self.is_connected = False
            self.update_connection_ui()
        else:
            # Mostrar PopUp de conexión
            self.connection_screen = ConnectionScreen(
                on_connect_callback=self.on_connection_selected
            )
            self.connection_screen.open()
    
    def on_connection_selected(self, port, baudrate):
        """
        Callback cuando se selecciona puerto y baud rate
        
        Args:
            port (str): Puerto serial seleccionado
            baudrate (int): Velocidad seleccionada
        """
        if self.serial_driver.connect(port, baudrate):
            self.is_connected = True
            self.update_connection_ui()
        else:
            self.is_connected = False
            self.update_connection_ui()
    
    def update_connection_ui(self):
        """Actualiza la interfaz según el estado de conexión"""
        if self.is_connected:
            self.status_label.text = f"Conectado a {self.serial_driver.serial.port}"
            self.status_label.color = COLOR_CONNECTED
            self.connect_btn.text = "Desconectar"
        else:
            self.status_label.text = "Desconectado"
            self.status_label.color = COLOR_DISCONNECTED
            self.connect_btn.text = "Conectar"
    
    def update_ui(self, dt):
        """
        Actualización periódica de la interfaz
        Lectura de telemetría y actualización de widgets
        """
        if self.is_connected:
            # Leer telemetría disponible
            telemetry = self.serial_driver.get_telemetry()
            if telemetry:
                self.control_screen.update_telemetry(telemetry)


# Punto de entrada
if __name__ == "__main__":
    app = RGBControlApp()
    app.run()
