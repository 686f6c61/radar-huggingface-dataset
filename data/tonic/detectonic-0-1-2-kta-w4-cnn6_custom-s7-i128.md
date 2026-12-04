# Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s7-i128

## Resumen

detectonic-0.1.2-KTA-w4-cnn6_custom-s7-i128 es un clasificador de audio de muy baja huella computacional desarrollado por Tonic, orientado a la deteccion acustica de drones y a la deteccion de eventos de activacion (wake) en sistemas de contramedidas anti-UAS (c-uas). No es un modelo de lenguaje: se trata de una red neuronal convolucional especializada en audio, exportada a ONNX y TFLite para su ejecucion en microcontroladores y dispositivos de borde, con el ESP32-S3 como plataforma de referencia declarada.

El modelo forma parte de la familia detectonic y deriva del checkpoint Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 mediante un proceso de cuantizacion a 4 bits (w4) y la sustitucion del backbone por una CNN propia de 6 capas (cnn6_custom). Trabaja sobre ventanas de audio de 5 segundos con una tasa de muestreo de 16 kHz (el sufijo s7 hace referencia a la configuracion de ventana) y un tamano de entrada de 128 (i128), presumiblemente el numero de bandas o marcos de la representacion tiempo-frecuencia.

Su relevancia practica esta en el despliegue en dispositivos con recursos muy limitados: el autor declara una latencia de 2.424 ms en un ESP32-S3 y un ciclo de trabajo de activacion del 64,88 %, lo que lo situa en la categoria de modelos de "deteccion continua con bajo consumo" para vigilancia acustica de bajo coste. La licencia Apache 2.0 facilita su integracion comercial, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional personalizada de 6 capas (cnn6_custom), derivada de un backbone SqueezeNet 1.1 en el modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada: ventanas de 5 s a 16 kHz, entrada de 128) |
| Tipos de cuantizacion | pesos a 4 bits (w4); exportacion a ONNX y TFLite para inferencia en borde |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (libreria onnxruntime) |
| Tarea | audio-classification (deteccion de dron y wake acustico) |
| Modelo base | Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 |
| Dataset de entrenamiento | Tonic/unified-drone-acoustic-cuas |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de 6 capas convolucionales (cnn6_custom) que sustituye al backbone SqueezeNet 1.1 presente en el modelo base. El modelo opera sobre ventanas de audio de 5 segundos muestreadas a 16 kHz, con una representacion de entrada de dimension 128; el sufijo s7 identifica la configuracion de ventana y el i128 el tamano de la entrada. Los pesos se cuantizan a 4 bits (w4), lo que reduce drasticamente el espacio de almacenamiento y el coste de inferencia, a costa de una perdida de precision que el autor compensa con la arquitectura cnn6 personalizada.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, una coleccion unificada de audio acustico para contramedidas anti-dron. No se dispone de informacion sobre el numero exacto de horas de audio, la composicion del dataset, el uso de aumentacion de datos ni la presencia de fases de ajuste fino con RLHF o DPO (tecnicas no aplicables a un clasificador de audio). La innovacion tecnica principal es la combinacion de cuantizacion a 4 bits con una CNN ligera y exportacion a ONNX/TFLite para inferencia en ESP32-S3, lo que permite ejecutar deteccion continua en un microcontrolador con un ciclo de trabajo de activacion declarado del 64,88 %.

## Capacidades

- Clasificacion de audio para deteccion de drones (deteccion binaria y posiblemente multiclase de eventos acusticos).
- Deteccion de eventos de activacion (wake) para despertar el sistema de vigilancia y ahorrar energia.
- Inferencia en microcontroladores y dispositivos de borde (ESP32-S3 como referencia declarada).
- Ejecucion en ONNX Runtime y TFLite, con pesos cuantizados a 4 bits.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades multilingues, de vision ni de audio generativo.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Vigilancia acustica perimetral de bajo coste: el modelo se ejecuta en un ESP32-S3 y clasifica ventanas de 5 s de audio para detectar la presencia de drones cerca de instalaciones criticas, con una latencia declarada de 2.424 ms por inferencia.
- Sistemas de contramedidas anti-UAS (c-uas): integrado en una red de sensores acusticos distribuidos, el modelo activa la cadena de deteccion y seguimiento solo cuando detecta un evento de wake, reduciendo el consumo energetico del nodo.
- Nodos de sensor autonomos alimentados por bateria o panel solar: el ciclo de trabajo de activacion del 64,88 % y la cuantizacion a 4 bits permiten periodos de escucha prolongados en dispositivos sin GPU.
- Monitorizacion de aeropuertos y espacio aereo urbano: el modelo puede desplegarse en estaciones de escucha fijas para complementar radares y sensores opticos en la deteccion de aeronaves no tripuladas.
- Investigacion en acustica de drones: sirve como linea base reproducible (ONNX/TFLite, licencia Apache 2.0) para comparar tecnicas de cuantizacion y arquitecturas ligeras sobre el dataset unified-drone-acoustic-cuas.
- Prototipado rapido en hardware de bajo coste: al estar exportado a TFLite, se puede integrar en placas como ESP32-S3 o en dispositivos con acelerador NPU ligero para validar pipelines de deteccion acustica antes de invertir en hardware superior.
- Seguridad en infraestructuras industriales: deteccion de intrusion de drones en refinerias, plantas quimicas o subestaciones electricas mediante sensores acusticos de bajo coste conectados en malla.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 unificado de validacion (unified_val_F1) | 0,9967 | windows_5s validation |
| Ciclo de trabajo de activacion (wake_duty_cycle) | 0,6488 | windows_5s validation |
| F1 de wake en conjunto retenido (heldout_wake_F1) | 0 | no especificado |
| Latencia en ESP32-S3 (latency_ms_esp32_s31) | 2.424 ms | ESP32-S3 |

El valor de heldout_wake_F1 igual a 0 es especialmente relevante: indica que el modelo no generaliza la deteccion de eventos de wake a datos no vistos, lo que supone una limitacion critica para produccion. El F1 unificado de 0,9967 debe interpretarse con cautela al proceder de validacion sobre el mismo dataset de entrenamiento y no estar verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en CPU y microcontroladores, no para GPU.
- GPU recomendadas: no aplica; el despliegue objetivo es ESP32-S3 y dispositivos de borde con ONNX Runtime o TFLite.
- Cabe en GPU consumer: si, pero es irrelevante para su proposito; cualquier GPU moderna puede ejecutarlo con holgura.
- Opciones de despliegue: ONNX Runtime, TFLite (incluido TFLite Micro para microcontroladores), y potencialmente conversiones a otros runtimes de borde.
- Latencia declarada: 2.424 ms por inferencia en ESP32-S3.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparacion con alternativas de deteccion acustica de drones (por ejemplo, clasificadores basados en YAMNet, PANNs o modelos acusticos genericos) no puede realizarse sin datos verificables de parametros, contexto y rendimiento. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- El valor heldout_wake_F1 = 0 indica que el modelo no generaliza la deteccion de wake a datos retenidos; no es apto para produccion sin reentrenamiento o validacion adicional.
- El F1 de 0,9967 procede de validacion sobre el mismo dataset y no esta verificado de forma independiente; puede reflejar sobreajuste.
- La cuantizacion a 4 bits puede degradar la precision en condiciones acusticas distintas a las del entrenamiento (ruido de fondo, reverberacion, otros tipos de dron).
- No hay informacion sobre sesgos acusticos: el modelo puede estar sesgado hacia los tipos de dron, motores y entornos presentes en el dataset unified-drone-acoustic-cuas.
- El acceso al repositorio esta restringido (gated); es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier uso fuera de clasificacion de audio es inadecuado.
- La latencia de 2.424 ms en ESP32-S3 limita la frecuencia de inferencia a aproximadamente 0,4 inferencias por segundo, insuficiente para seguimiento en tiempo real de trayectorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s7-i128
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Perfil del autor en Hugging Face: https://huggingface.co/Tonic
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
