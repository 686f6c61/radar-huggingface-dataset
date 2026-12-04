# Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42-i160

## Resumen

Detectonic 0.1.2 es un clasificador de audio de muy baja complejidad diseñado para la detección acústica de drones en el contexto de sistemas anti-UAS (counter-UAS, C-UAS). Lo publica el usuario Tonic bajo licencia Apache 2.0 y forma parte de la familia Detectonic, una línea de modelos de "wake" acústico pensados para ejecutarse en microcontroladores y dispositivos de borde (edge AI), incluyendo ESP32. Este modelo concreto es la variante w4 de la iteración 0.1.2, construida sobre MobileNetV2 con factor de anchura 0,5 y una semilla de entrenamiento fija (s42), con una entrada de 160 dimensiones.

El modelo resuelve un problema muy específico: clasificar ventanas de audio de 5 segundos para detectar la presencia de drones mediante señales acústicas, actuando como etapa de activación (wake) que decide cuándo merece la pena procesar audio con un clasificador mayor. La relevancia actual reside en su orientación a despliegue en hardware de muy bajos recursos, con formatos ONNX y TFLite y un objetivo declarado de latencia en ESP32.

Se trata de un modelo derivado (fine-tune y cuantización) del modelo base `Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, lo que lo sitúa en una cadena de iteraciones internas del autor más que en un modelo de propósito general. No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (factor de anchura 0,5) para clasificación de audio; variante w4 de la familia Detectonic |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 5 segundos (según etiqueta del dataset de validación) |
| Tipos de cuantizacion | w4 (cuantización de 4 bits, según el nombre del modelo); pesos en ONNX y TFLite |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime) y TFLite |
| Entrada | 160 dimensiones (según el sufijo i160 del identificador) |
| Modelo base | Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tarea | audio-classification (detección de wake de dron y clasificación de sonido) |

## Arquitectura y entrenamiento

La arquitectura se basa en MobileNetV2 con factor de anchura 0,5, una red convolucional ligera originalmente diseñada para visión y aquí adaptada a clasificación de audio. El modelo emplea un esquema de cuantización w4 (4 bits), lo que reduce drásticamente el tamaño de los pesos y el coste computacional, a costa de una posible pérdida de precisión. El sufijo "i160" indica una dimensión de entrada de 160, y "s42" una semilla de entrenamiento fija que facilita la reproducibilidad.

El entrenamiento se realizó sobre el dataset `Tonic/unified-drone-acoustic-cuas`, un conjunto unificado de audio acústico para C-UAS. No se dispone de información sobre el número de horas de audio, la composición exacta del dataset, el uso de técnicas de aumento de datos ni si se aplicaron procesos de ajuste fino adicionales (RLHF/DPO no aplican a un clasificador de audio). El modelo deriva del checkpoint `detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, sobre el que se aplicó un cambio de arquitectura (de SqueezeNet a MobileNetV2) y una cuantización más agresiva (de w3 a w4).

## Capacidades

- Clasificación de audio binaria o multiclase para detección de presencia de drones en ventanas de 5 segundos.
- Etapa de activación (wake) acústica: decide cuándo activar un pipeline de análisis más costoso.
- Clasificación de sonido general dentro del dominio acústico del dataset de entrenamiento.
- Ejecución en dispositivos de borde mediante ONNX Runtime y TFLite, incluyendo microcontroladores como ESP32.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión ni audio generativo.

## Casos de uso

- Detección perimetral de drones en instalaciones críticas: el modelo se ejecuta en nodos de bajo consumo con micrófonos y activa una alarma o un clasificador más pesado cuando detecta señal acústica de dron, reduciendo el consumo energético del sistema.
- Vigilancia de infraestructuras con ESP32: gracias a su cuantización w4 y sus formatos ONNX/TFLite, puede desplegarse en microcontroladores con memoria limitada para monitorización continua de ruido aéreo.
- Filtrado previo en pipelines de seguridad: como etapa de wake, descarta el 100 % del audio sin drones y solo reenvía segmentos candidatos a un modelo mayor, ahorrando ancho de banda y cómputo.
- Investigación en C-UAS acústico: sirve como baseline ligero y reproducible (semilla fija s42) para comparar arquitecturas y niveles de cuantización en la detección de drones.
- Sistemas de alerta en entornos urbanos o rurales: despliegue en estaciones de bajo coste alimentadas por batería o energía solar para detectar tráfico de drones no autorizado.
- Integración en plataformas de robótica y drones: uso embarcado para que un vehículo detecte la proximidad de otros drones mediante audio y ajuste su comportamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| unified_val_F1 | 0,9981 | windows_5s validation |
| wake_duty_cycle | 0,6485 | windows_5s validation |
| heldout_wake_F1 | 0 | windows_5s validation |
| latency_ms_esp32_s31 | 2050,3 ms | ESP32 (s31) |

El valor de F1 en validación unificada es muy alto (0,9981), pero conviene interpretarlo con cautela: el F1 en el conjunto held-out de wake es 0, lo que sugiere un fallo de generalización o un problema de configuración en esa métrica concreta. El duty cycle de wake (0,6485) indica que la etapa de activación se dispara aproximadamente el 65 % del tiempo, un valor alto para un detector de wake que idealmente debería ser más selectivo. La latencia declarada en ESP32 es de unos 2 segundos por inferencia, adecuada solo para aplicaciones no críticas en tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la cuantización w4, el modelo es extremadamente pequeño y no requiere GPU dedicada.
- GPU recomendadas: no necesarias; el modelo está pensado para CPU y microcontroladores.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU de un solo núcleo.
- Despliegue: ONNX Runtime y TFLite; también es posible usar intérpretes de TFLite Micro en microcontroladores.
- Latencia: ~2050 ms declarados en ESP32 (s31); en CPU/GPU será muy inferior, aunque no se proporcionan cifras.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantización | Contexto/entrada | Licencia | Acceso |
|---|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42-i160 | MobileNetV2 x0,5 | w4 | ventanas de 5 s, entrada 160 | Apache 2.0 | Restringido (gated) |
| detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 (modelo base) | SqueezeNet 1.1 | w3 | no disponible | Apache 2.0 (presumible) | no disponible |
| Otros modelos C-UAS acústicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El F1 en el conjunto held-out de wake es 0, lo que indica un posible fallo de generalización a condiciones no vistas; no debe asumirse un rendimiento de 0,9981 en producción.
- El duty cycle de wake (0,6485) implica que la etapa de activación se dispara con frecuencia, lo que puede generar falsos positivos y consumo innecesario.
- La cuantización w4 puede degradar la precisión frente a versiones de mayor precisión; no se ofrecen comparativas de precisión entre cuantizaciones.
- El modelo está entrenado sobre un dataset específico (`Tonic/unified-drone-acoustic-cuas`); su comportamiento fuera de ese dominio acústico es desconocido.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en entornos reales.
- No se dispone de información sobre sesgos acústicos (por ejemplo, sensibilidad a ruidos ambientales específicos) ni sobre el proceso de recogida de datos.
- La latencia en ESP32 (~2 s) limita su uso en aplicaciones que requieran respuesta en tiempo real estricto.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42-i160
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
