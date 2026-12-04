# Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7-i160

## Resumen

Detectonic 0.1.2 KTA w4 es un clasificador de audio de muy baja complejidad, desarrollado por Tonic dentro de la familia Detectonic, orientado a la deteccion acustica de drones y a la deteccion de palabras de activacion (wake) en el contexto de sistemas C-UAS (counter-unmanned aircraft systems). No es un modelo de lenguaje: es una red convolucional de vision reutilizada para espectrogramas de audio, disenada para ejecutarse en microcontroladores y dispositivos de borde, en concreto en ESP32-S3.

El modelo se construye sobre un backbone MobileNetV2 con factor de anchura 0,5, cuantizado a 4 bits (w4) y con un paso de ventana de 5 segundos (s7) y una entrada de 160 dimensiones (i160). Deriva del modelo base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, del que hereda la tarea y el pipeline de entrenamiento, y se distribuye en formatos ONNX y TFLite para inferencia con onnxruntime.

Su relevancia actual reside en el despliegue en el extremo: ofrece deteccion acustica de drones con un F1 declarado de 0,9971 en validacion y una latencia de aproximadamente 2 segundos por inferencia en un ESP32-S3, lo que permite vigilancia acustica de bajo consumo sin depender de la nube. El acceso es restringido (gated) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (backbone MobileNetV2, factor de anchura 0,5) sobre representacion acustica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 5 s, paso s7, entrada i160) |
| Tipos de cuantizacion | w4 (4 bits), indicado en el nombre del modelo |
| Idiomas soportados | no disponible (clasificacion acustica, no lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional para clasificacion de audio, con MobileNetV2 (anchura 0,5) como extractor de caracteristicas sobre espectrogramas. El identificador del modelo codifica la configuracion de ventana: ventanas de 5 segundos (s7), entrada de 160 dimensiones (i160) y cuantizacion a 4 bits (w4). El modelo deriva del base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, un modelo previo de la misma familia con backbone SqueezeNet y cuantizacion w3, lo que sugiere una iteracion de destilacion o reentrenamiento hacia un backbone mas capaz y una cuantizacion distinta.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, un corpus unificado de audio para deteccion acustica de drones en escenarios C-UAS. La model card no detalla el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste fino especifico. La innovacion tecnica principal es la combinacion de un backbone ligero con cuantizacion agresiva a 4 bits y un diseno de ventana orientado a la deteccion de activacion (wake) en dispositivos de muy bajos recursos, con un duty cycle de activacion declarado de 0,6482.

## Capacidades

- Clasificacion de audio binaria/multiclase para deteccion de presencia de dron en flujos acusticos.
- Deteccion de palabra de activacion (wake) acustica para activar el pipeline de clasificacion solo cuando procede, reduciendo consumo.
- Inferencia en dispositivos de borde de muy bajos recursos (ESP32-S3) gracias a la cuantizacion w4 y al backbone MobileNetV2 0,5.
- Ejecucion en formatos ONNX y TFLite, compatible con onnxruntime y con el runtime de TFLite en microcontroladores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades multilingues ni de generacion de texto.
- Capacidad especial: modo de bajo consumo con activacion condicionada por wake word acustica.

## Casos de uso

- Vigilancia acustica perimetral de bajo coste: desplegar el modelo en nodos ESP32-S3 con microfono para detectar la aproximacion de drones en instalaciones criticas, usando la wake word para despertar el clasificador y ahorrar bateria.
- Deteccion de drones en entornos urbanos con sensores distribuidos: multiples nodos de borde que clasifican audio localmente y solo envian alertas cuando se supera el umbral, reduciendo ancho de banda y coste de nube.
- Proteccion de infraestructuras criticas (aeropuertos, subestaciones, plantas industriales): integracion en redes de sensores acusticos C-UAS con latencia de aproximadamente 2 s por inferencia en ESP32-S3.
- Monitoreo de fauna y espacios naturales: adaptacion del pipeline de clasificacion acustica para distinguir ruido de dron de otras fuentes sonoras en entornos remotos sin conectividad.
- Sistemas de alerta temprana en eventos multitudinarios: despliegue en dispositivos portatiles de bajo consumo para detectar zumbidos de dron en zonas de concentracion.
- Investigacion en edge AI acustica: uso como baseline reproducible para experimentos de cuantizacion w3/w4 y comparacion de backbones (SqueezeNet frente a MobileNetV2) en tareas de clasificacion de audio.
- Integracion en pipelines de seguridad industrial: activacion de protocolos automaticos (camaras, inhibidores, notificaciones) cuando el modelo detecta la firma acustica de un dron.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 (validacion windows_5s) | 0,9971 |
| wake_duty_cycle | 0,6482 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 2055,6 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y microcontroladores, no en GPU.
- GPU recomendadas: no aplica; no se requiere GPU para la inferencia prevista.
- Cabe en consumer GPU y en microcontroladores: si, esta disenado para ESP32-S3 (latencia declarada de 2055,6 ms por inferencia en ese dispositivo).
- Opciones de despliegue: onnxruntime (formato ONNX), TFLite (formato TFLite), runtime de microcontroladores para ESP32-S3.
- Latencia y throughput: latencia de aproximadamente 2,06 s por inferencia en ESP32-S3 segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Cuantizacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7-i160 | MobileNetV2 0,5 | w4 | Deteccion acustica de dron + wake | Apache 2.0 | Gated en Hugging Face |
| detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 | SqueezeNet 1,1 | w3 | Deteccion acustica de dron + wake | no disponible | Hugging Face (modelo base) |
| Otros clasificadores acusticos de dron de borde | no disponible | no disponible | Deteccion acustica de dron | no disponible | no disponible |

No se dispone de datos publicos de benchmarks de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El F1 en el conjunto heldout de wake es 0, lo que indica un fallo grave de generalizacion en la deteccion de wake fuera de la validacion; no debe asumirse un rendimiento del 0,9971 en produccion.
- El F1 de 0,9971 corresponde a validacion sobre el dataset del autor y no esta verificado de forma independiente.
- La latencia de 2055,6 ms por inferencia en ESP32-S3 limita la frecuencia de muestreo efectiva y puede ser insuficiente para deteccion en tiempo real de drones rapidos.
- Es un clasificador acustico, no un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Riesgo de falsos positivos y negativos ante ruido ambiental, condiciones meteorologicas y drones con firmas acusticas distintas a las del dataset de entrenamiento.
- No hay informacion sobre sesgos del dataset ni sobre la diversidad de entornos, tipos de dron y condiciones de grabacion.
- El acceso al modelo es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en produccion automatizada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia del dataset y su licencia antes de uso comercial.
- El tamano del repositorio es de 0,0 GB, lo que sugiere pesos muy pequenos; conviene verificar la integridad de los artefactos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7-i160
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada.
