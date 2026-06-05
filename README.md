# LED RGB Serial Control System
## Comunicación Serial PC - Microcontrolador con Interfaz Gráfica

Sistema de control de LED RGB mediante comunicación serial entre una **Raspberry Pi Pico 2** y una aplicación de escritorio **Python-Kivy**, implementando arquitectura de 3 capas: Hardware, Drivers y Aplicación.

---

## 📐 Arquitectura del Proyecto

```
┌─────────────────────────────────────────────────────────┐
│   CAPA 3: APLICACIÓN (Python-Kivy)                      │
│  • GUI interactiva con Sliders, Buttons, Checkbox       │
│  • PopUp para selección de Puerto y Baud Rate           │
│  • Progress Bar para visualización del ADC              │
│  • Estado en tiempo real                                │
└─────────────────────────────────────────────────────────┘
           ▲                           │
           │                           │
        (Lee)                      (Escribe)
           │                           │
           └───────────┬───────────────┘
                       │
┌───────────────────────────────────────────────────────────┐
│   CAPA 2: DRIVER SERIAL (Python)                          │
│  • Protocolo: $RXXGXXBXX# (PC→Pico)                      │
│  •          $PXVXXX# (Pico→PC)                           │
│  • Parseo y validación de tramas                         │
│  • Serialización de comandos                             │
│  • Manejo de errores y reconexión                        │
└───────────────────────────────────────────────────────────┘
           ▲                           │
           │                           │
       Puerto Serial (UART)         (Datos binarios)
           │                           │
           └───────────┬───────────────┘
                       │
┌───────────────────────────────────────────────────────────┐
│   CAPA 1: FIRMWARE (Raspberry Pi Pico 2 - MicroPython)   │
│  • PWM para control de intensidad de LEDs RGB            │
│  • Lectura ADC del potenciómetro (0-100%)                │
│  • Lectura de botón/pulsador (GPIO digital)              │
│  • Parser de comandos serial recibidos                   │
│  • Envío de telemetría al PC                             │
└───────────────────────────────────────────────────────────┘
```

---

## 🔌 Especificación de Comunicación Serial

### **PC → Microcontrolador** (Control)
**Formato:** `$RXXGXXBXX#`

| Campo | Descripción | Rango |
|-------|-------------|-------|
| `$` | Byte de inicio | - |
| `R` | Canal Red (PWM) | - |
| `XX` | Valor duty Red | 00-99 |
| `G` | Canal Green (PWM) | - |
| `XX` | Valor duty Green | 00-99 |
| `B` | Canal Blue (PWM) | - |
| `XX` | Valor duty Blue | 00-99 |
| `#` | Byte de fin | - |

**Ejemplos:**
- `$R50G75B100#` → R:50%, G:75%, B:100%
- `$R00G00B00#` → LED apagado

---

### **Microcontrolador → PC** (Telemetría)
**Formato:** `$PXVXXX#`

| Campo | Descripción | Valor |
|-------|-------------|-------|
| `$` | Byte de inicio | - |
| `P` | Prefijo Pulsador | - |
| `X` | Estado pulsador | 0=suelto, 1=presionado |
| `V` | Prefijo Potenciómetro | - |
| `XXX` | Valor ADC en porcentaje | 000-100 |
| `#` | Byte de fin | - |

**Ejemplos:**
- `$P0V050#` → Pulsador suelto, Potenciómetro 50%
- `$P1V100#` → Pulsador presionado, Potenciómetro 100%

---

## 📁 Estructura de Directorios

```
led-rgb-serial-control/
│
├── README.md                          # Este archivo
├── requirements.txt                   # Dependencias Python
│
├── firmware/                          # CAPA 1: Firmware Pico 2
│   ├── main.py                        # Programa principal
│   ├── config.py                      # Configuración de pines y parámetros
│   ├── hardware/                      # Capa de hardware
│   │   ├── __init__.py
│   │   ├── led_controller.py          # Control de LEDs RGB (PWM)
│   │   ├── adc_reader.py              # Lectura de ADC (Potenciómetro)
│   │   └── button_reader.py           # Lectura de botón (GPIO)
│   │
│   ├── drivers/                       # Capa de drivers
│   │   ├── __init__.py
│   │   ├── uart_driver.py             # Driver UART serial
│   │   └── protocol_parser.py         # Parser del protocolo serial
│   │
│   └── app/                           # Capa de aplicación firmware
│       ├── __init__.py
│       └── main_app.py                # Lógica principal del firmware
│
├── pc-app/                            # CAPA 2-3: Aplicación Python
│   ├── main.py                        # Punto de entrada
│   ├── config.py                      # Configuración general
│   │
│   ├── hardware/                      # Capa de hardware (emulación)
│   │   ├── __init__.py
│   │   └── serial_port.py             # Abstracción del puerto serial
│   │
│   ├── drivers/                       # CAPA 2: Driver serial
│   │   ├── __init__.py
│   │   ├── serial_driver.py           # Driver de comunicación serial
│   │   ├── protocol.py                # Protocolos de comunicación
│   │   └── command_builder.py         # Constructor de comandos
│   │
│   ├── app/                           # CAPA 3: Aplicación GUI
│   │   ├── __init__.py
│   │   ├── main_app.py                # Aplicación Kivy
│   │   ├── screens/                   # Pantallas de la aplicación
│   │   │   ├── __init__.py
│   │   │   ├── connection_screen.py   # PopUp de conexión
│   │   │   └── control_screen.py      # Pantalla de control
│   │   │
│   │   └── widgets/                   # Widgets personalizados
│   │       └── __init__.py
│   │
│   └── kv/                            # Archivos Kivy (.kv)
│       ├── main.kv
│       ├── connection_popup.kv
│       └── control_screen.kv
│
└── docs/                              # Documentación
    ├── PROTOCOL.md                    # Especificación del protocolo
    ├── PINOUT.md                      # Esquema de conexiones Pico 2
    ├── INSTALLATION.md                # Guía de instalación
    └── USAGE.md                       # Guía de uso
```

---

## 🛠️ Componentes por Capa

### **CAPA 1: FIRMWARE (Raspberry Pi Pico 2)**
- Control PWM de LEDs RGB
- Lectura ADC del potenciómetro
- Lectura de estado del botón/pulsador
- Parser del protocolo serial
- Transmisión de telemetría

### **CAPA 2: DRIVER SERIAL (Python)**
- Comunicación bidireccional por puerto serial
- Parseo de comandos recibidos
- Construcción de comandos a enviar
- Manejo de errores y reconexión
- Cola de comandos

### **CAPA 3: APLICACIÓN GUI (Python-Kivy)**
- Interfaz gráfica intuitiva
- PopUp modal para conexión (Puerto → Baud Rate)
- Sliders para control PWM de cada color RGB
- Buttons para encender/apagar colores individuales
- Checkbox para estado del pulsador
- Progress bar para valor del ADC
- Indicador de conexión

---

## 📦 Requisitos

### Hardware
- Raspberry Pi Pico 2
- LED RGB (cátodo común)
- 3 resistencias 330Ω (limitador de corriente)
- 1 botón/pulsador con pull-up/pull-down
- 1 potenciómetro 10kΩ
- Cable USB para comunicación serie

### Software (PC)
- Python 3.8+
- Kivy 2.0+
- PySerial

---

## 🚀 Instalación Rápida

### 1. Instalación en PC
```bash
# Clonar o descargar el proyecto
cd led-rgb-serial-control

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Instalación en Raspberry Pi Pico 2
```bash
# Flashear MicroPython (desde PC)
# Ver docs/INSTALLATION.md para instrucciones detalladas

# Copiar archivos firmware/ a la Pico 2
```

### 3. Ejecutar aplicación
```bash
python pc-app/main.py
```

---

## 📋 Casos de Uso

1. **Encender/Apagar LEDs RGB** → Buttons en GUI → Serial → Firmware → PWM
2. **Ajustar intensidad** → Sliders en GUI → Serial → Firmware → Ajuste PWM
3. **Leer pulsador** → Firmware lee GPIO → Serial → GUI muestra Checkbox
4. **Leer potenciómetro** → Firmware lee ADC → Serial → GUI muestra Progress Bar

---

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo licencia MIT.

---

## 👤 Autor

Desarrollado como Trabajo Práctico de Sistemas Electrónicos Embebidos.