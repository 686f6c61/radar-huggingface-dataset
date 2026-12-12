# YuminKim/omx-setup

## Resumen

`YuminKim/omx-setup` no es un modelo de aprendizaje automatico en el sentido convencional, sino un repositorio de Hugging Face etiquetado con el pipeline `robotics` y la libreria `lerobot`, que contiene una guia de resolucion de problemas (troubleshooting) para los motores Dynamixel del brazo robotico ROBOTIS OpenManipulator-X (OMX) en entornos de imitacion de aprendizaje con LeRobot. El autor, YuminKim, documenta los ajustes que resolvieron un fallo de sobrecarga (error 32) en el gripper esclavo (ID 16) durante sesiones de teleoperacion.

El contenido incluye scripts de diagnostico en Python sobre `dynamixel-sdk` (lectura de estado de motores, borrado de errores, reinicio y desactivacion de par), un parche de codigo (`omx_patches.diff`) para el codigo fuente de LeRobot, y un archivo de calibracion (`omx_calibration.tar.gz`) con los valores medidos en su montaje concreto. No contiene pesos de red neuronal, arquitectura de transformer ni datos de entrenamiento.

Es relevante para desarrolladores e investigadores que replican flujos de aprendizaje por imitacion con LeRobot sobre hardware OpenManipulator-X y se enfrentan a sobrecalentamiento, sobrecarga o desalineacion entre brazo lider y esclavo. El repositorio ocupa 0.0 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; repositorio de configuracion y utilidades) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta redactada en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (incluye `omx_patches.diff` y `omx_calibration.tar.gz`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define una red neuronal ni un proceso de entrenamiento. Su contenido tecnico es un conjunto de procedimientos operativos y scripts de bajo nivel que hablan con los motores Dynamixel mediante el protocolo Dynamixel Protocol 2.0 a 1 000 000 baudios. Los scripts usan `dynamixel_sdk` (`PortHandler`, `PacketHandler`, `ping`, `read1ByteTxRx`, `reboot`, `write1ByteTxRx`) y recorren los puertos `/dev/ttyUSB*` y `/dev/ttyACM*` para descubrir motores con ID entre 1 y 30.

La configuracion documentada que resolvio el fallo en el gripper ID 16 es: `Current_Limit` 600, `Goal_Current` 100 (200 durante el movimiento), ganancias de posicion P 800 / I 0 / D 0, rango de operacion 2123–2873 y la opcion de linea de comandos `--teleop.gripper_open_pos=95`. El repositorio tambien incluye una herramienta CLI externa llamada OMX-Doctor para aplicar el mismo diagnostico sin clonar ni compilar LeRobot.

## Capacidades

- Diagnostico de estado de motores Dynamixel: lectura de modelo, posicion, corriente, temperatura, par y byte de error (bits `InputVoltage`, `Overheating`, `EncoderError`, `ElectricalShock`, `Overload`).
- Deteccion automatica de puertos serie y de motores conectados mediante `ping`.
- Borrado de errores y reinicio de motores (`reboot`) seguido de desactivacion de par (`Torque_Enable = 0`).
- Monitorizacion continua de motores (`watch_motor.py`) y comparacion de posiciones (`compare_pos.py`).
- Aplicacion de un parche al codigo fuente de LeRobot mediante `git apply` con `omx_patches.diff`.
- Restauracion de calibracion completa desde `omx_calibration.tar.gz` en `~/.cache/huggingface/lerobot/calibration`.
- Ajuste de apertura del gripper en teleoperacion mediante opciones de linea de comandos.
- No incluye generacion de texto, razonamiento, codigo generativo, vision, audio ni tool calling.

## Casos de uso

- Puesta a punto de un OpenManipulator-X con LeRobot: seguir la guia para leer el estado de los 12 motores, identificar el byte de error y decidir si el problema es de sobrecarga, temperatura o cableado antes de tocar el software de control.
- Resolucion de sobrecarga recurrente en el gripper: aplicar los valores de `Current_Limit` 600 y `Goal_Current` 100/200 y verificar con `motor_status.py` que el error 32 desaparece y la temperatura baja de 44 grados.
- Recuperacion tras un cierre anomalo del programa de control: ejecutar el bloque de borrado de errores y desactivacion de par para evitar que los motores queden calientes sin ninguna orden activa.
- Calibracion de rango de movimiento: medir los limites reales del brazo (en el ejemplo, 2123–2873) y reflejarlos en la configuracion para evitar que el gripper golpee los topes mecanicos.
- Alineacion de brazo lider y esclavo en teleoperacion: usar `compare_pos.py` para comparar posiciones y corregir el desfase antes de grabar episodios de imitacion.
- Ajuste de la apertura del gripper esclavo: pasar `--teleop.gripper_open_pos=95` cuando el gripper no abre lo suficiente para la tarea de manipulacion.
- Integracion en un pipeline de CI o script de arranque: invocar `motor_status.py` como comprobacion previa a cada sesion de entrenamiento para detectar motores en error antes de grabar datos.
- Replicacion en otros brazos con Dynamixel Protocol 2.0: los capitulos 1 a 3 son independientes del software de control y se pueden reutilizar en cualquier montaje con estos servos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye valores medidos en el montaje del autor (corriente, temperatura, posiciones y rango de operacion), pero no constituyen una evaluacion comparativa de rendimiento.

## Requisitos de hardware

- Brazo ROBOTIS OpenManipulator-X con servos Dynamixel (en el ejemplo aparecen modelos 1060, 1190 y 1200) y adaptador de bus serie USB.
- Ordenador con Python y `dynamixel-sdk` instalado (`pip install dynamixel-sdk`); no requiere GPU.
- Permisos de acceso a los puertos serie (`/dev/ttyUSB*`, `/dev/ttyACM*`); el propio repositorio advierte del fallo de apertura si el usuario no pertenece al grupo `dialout`.
- Interfaz de bus a 1 000 000 baudios.
- Para la parte de LeRobot: instalacion funcional de LeRobot, acceso a `~/.cache/huggingface/lerobot/calibration` y capacidad de aplicar parches con `git apply`.
- No aplica VRAM, GPU recomendada, vLLM, llama.cpp, Ollama ni TGI: el repositorio no contiene pesos de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Hardware objetivo | Licencia | Utilidad |
|---|---|---|---|---|
| YuminKim/omx-setup | Guia de troubleshooting, parches y calibracion | OpenManipulator-X + LeRobot | Apache 2.0 | Resolver sobrecarga y desalineacion en OMX |
| OMX-Doctor (yanwoo8) | Herramienta CLI de diagnostico | OpenManipulator-X | no disponible | Mismo diagnostico sin clonar LeRobot |
| Documentacion oficial de ROBOTIS | Manuales de Dynamixel y OMX | Servos Dynamixel | no disponible | Referencia de protocolo y limites de fabrica |

No se dispone de datos para comparar con otros repositorios de calibracion de LeRobot en la informacion proporcionada.

## Limitaciones y advertencias

- Los valores numericos del repositorio son mediciones del montaje del autor; la propia documentacion recomienda medir cada robot con el mismo procedimiento en lugar de copiarlos directamente.
- La documentacion esta redactada en coreano, lo que puede dificultar su uso a lectores que no lo dominen.
- El parche `omx_patches.diff` esta pensado para una version concreta del codigo fuente de LeRobot; aplicarlo sobre otra version puede fallar o introducir comportamiento no deseado.
- El archivo de calibracion corresponde a un robot fisico concreto; restaurarlo en otro montaje puede producir desalineaciones.
- Los scripts asumen IDs de motor entre 1 y 30 y una velocidad de 1 000 000 baudios; configuraciones distintas no se detectaran correctamente.
- El repositorio no incluye pruebas automatizadas ni validacion en otros modelos de brazo.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no existe garantia alguna sobre el hardware ni sobre los procedimientos descritos.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto por no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YuminKim/omx-setup
- Herramienta OMX-Doctor: https://github.com/yanwoo8/omx-doctor
- Libreria LeRobot: https://github.com/huggingface/lerobot
- SDK de Dynamixel: https://github.com/ROBOTIS-GIT/DynamixelSDK
- Documentacion de ROBOTIS OpenManipulator-X: https://emanual.robotis.com/docs/en/platform/openmanipulator_x/overview/
