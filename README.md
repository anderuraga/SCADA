# Proyecto SCADA – 3 Robots UR y Sistema de Cinta Transportadora

![Texto alternativo]( resources/screenshot/screenshot1.PNG)

## Descripción general

Este proyecto implementa un sistema SCADA (Supervisión, Control y Adquisición de Datos) para una línea de automatización industrial compuesta por tres brazos robóticos Universal Robots (UR) y una cinta transportadora.

El sistema SCADA permite la supervisión en tiempo real, el control y el registro de datos de todos los dispositivos conectados.

El objetivo principal es coordinar las operaciones robóticas y el flujo de materiales a través de la cinta transportadora, garantizando seguridad, eficiencia y trazabilidad.

---

## Arquitectura del sistema

### Componentes principales

De momento solo es una interfaz estatica sin conexión a los Robots y demás sensores.

* **SCADA HMI (Interfaz Hombre-Máquina)**

  * Panel de visualización en tiempo real (SIN TERMINAR)
  * Modos de control manual y automático (SIN TERMINAR)
  * Monitorización de alarmas y eventos (SIN TERMINAR)

* **3x Robots UR (Universal Robots)**

  * Robot UR 1: Estación de carga
  * Robot UR 2: Estación de procesamiento/manipulación
  * Robot UR 3: Estación de empaquetado/descarga

* **Sistema de cinta transportadora**

  * Cinta motorizada
  * Sensores de detección de piezas
  * Control de velocidad desde SCADA (SIN TERMINAR)


