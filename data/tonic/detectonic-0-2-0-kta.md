# Tonic/detectonic-0.2.0-KTA

## Resumen

detectonic-0.2.0-KTA es un modelo de clasificación de audio orientado a la detección acústica de drones y a la activación de wake words en entornos de sistemas anti-dron (C-UAS, *counter-unmanned aircraft systems*). Lo desarrolla el usuario Tonic y se distribuye a través de Hugging Face con acceso restringido (gated), lo que exige aceptar condiciones antes de descargar los pesos. No es un modelo de lenguaje: es un clasificador de audio de pequeño tamaño pensado para ejecutarse en el extremo (*edge*), incluyendo microcontroladores como el ESP32.

La versión 0.2.0 se construye sobre la base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, un modelo de arquitectura SqueezeNet 1.1 adaptado a audio, y se distribuye en formatos ONNX y TFLite para su despliegue con ONNX Runtime. El modelo combina una tarea de detección de activación (*wake*) con una clasificación de sonido más amplia, y está diseñado con un esquema de *duty cycle* (ciclo de trabajo) que permite mantener el consumo energético bajo en dispositivos alimentados por batería.

Su relevancia actual reside en la demanda creciente de soluciones de detección de drones de bajo coste y baja latencia en el borde, donde los modelos grandes de audio no caben en el hardware disponible. detectonic apuesta por un modelo compacto, cuantizado y con licencia Apache 2.0, aunque los resultados declarados presentan inconsistencias que conviene analizar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeNet 1.1 adaptada a clasificación de audio (basada en el modelo 0.1.1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; ventana de análisis de 5 s según dataset de validación) |
| Tipos de cuantizacion | pesos cuantizados (tag w6); detalles exactos no disponibles |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (librería onnxruntime) |

## Arquitectura y entrenamiento

El modelo se basa en SqueezeNet 1.1, una CNN compacta conocida por lograr una precisión razonable con muy pocos parámetros mediante módulos *fire* (convoluciones 1x1 seguidas de expansión 1x1 y 3x3). Sobre esa base, Tonic adapta la red para trabajar con representaciones acústicas (presumiblemente espectrogramas o características similares) y la entrena para dos tareas combinadas: detección de activación (*wake*) y clasificación de sonido en el contexto de detección de drones.

El entrenamiento utiliza el dataset Tonic/unified-drone-acoustic-cuas, con una partición de validación denominada "windows_5s" que sugiere ventanas de análisis de 5 segundos. El tag "w6" indica que los pesos están cuantizados, y el tag "gated" se refiere al acceso restringido en Hugging Face, no a una técnica de arquitectura. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de ajuste fino con refuerzo o destilación. La innovación principal es la orientación a despliegue en microcontroladores (ESP32) con un ciclo de trabajo de activación que reduce el consumo energético.

## Capacidades

- Detección acústica de drones en tiempo real sobre audio ambiental.
- Detección de wake words acústicas para activar el sistema de clasificación.
- Clasificación de sonido multi-clase en el dominio C-UAS.
- Ejecución en dispositivos de borde de muy bajos recursos (ESP32, según el benchmark de latencia).
- Exportación a ONNX y TFLite para integración en pipelines de inferencia ligeros.
- Modo de bajo consumo mediante ciclo de trabajo de activación (*wake duty cycle*).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Detección de drones en perímetros sensibles: el modelo clasifica ventanas de audio de 5 s y activa alertas cuando detecta firma acústica de dron, adecuado para despliegues en sensores distribuidos de bajo coste.
- Vigilancia de infraestructuras críticas: aeropuertos, plantas industriales o instalaciones penitenciarias pueden usar nodos ESP32 con el modelo para monitorizar el espacio aéreo cercano sin infraestructura de cómputo pesada.
- Activación por voz en dispositivos empotrados: el mecanismo de wake word permite que un dispositivo permanezca en modo de bajo consumo hasta detectar una palabra clave, reduciendo el consumo de batería.
- Monitorización ambiental con clasificación de sonido: el modelo puede distinguir eventos acústicos relevantes (dron frente a ruido de fondo) en estaciones de sensorización remota.
- Sistemas anti-dron integrados con otras modalidades: la salida de clasificación acústica puede fusionarse con radar o visión en un sistema C-UAS multi-sensor, aportando confirmación de baja latencia.
- Investigación en detección acústica de UAV: sirve como baseline compacto y reproducible (licencia Apache 2.0) para comparar técnicas de cuantización y despliegue en el borde.
- Prototipado educativo en TinyML: el formato TFLite y la arquitectura SqueezeNet lo hacen apto para demostraciones de clasificación de audio en microcontroladores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 | 0.9717 |
| wake_duty_cycle | 0.6328 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 2459.93 ms |

Advertencia: el valor de `heldout_wake_F1` es 0, lo que indica que el modelo no generaliza la detección de wake word a datos no vistos, y la latencia de ~2,46 s en ESP32 es alta para aplicaciones de tiempo real estricto. El F1 global de 0,9717 debe interpretarse con cautela dado el fallo en la métrica de wake word en el conjunto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repo (0,0 GB) y la arquitectura SqueezeNet, el modelo es extremadamente ligero (orden de pocos MB).
- GPU recomendadas: no requiere GPU; está pensado para CPU y microcontroladores.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU de gama baja.
- Despliegue: ONNX Runtime (librería declarada) y TFLite; compatible con entornos de inferencia en el borde.
- Latencia: ~2,46 s por ventana en ESP32 S3 según el autor; en CPU/GPU la latencia sería muy inferior, pero no se han publicado cifras.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, por arquitectura, SqueezeNet 1.1 es una CNN de referencia para el borde, pero no se han encontrado alternativas específicas de detección acústica de drones con datos públicos comparables en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-0.2.0-KTA | no disponible | ventana 5 s | F1 val 0,9717; wake F1 0 | Apache 2.0 | gated en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El `heldout_wake_F1` es 0: la detección de wake word no funciona en el conjunto reservado, lo que es un fallo crítico para el caso de uso principal.
- La latencia de ~2,46 s en ESP32 S3 puede ser incompatible con aplicaciones que requieran respuesta en tiempo real.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- No hay información sobre sesgos acústicos, robustez frente a ruido de fondo, ni condiciones de grabación del dataset.
- Riesgo de falsos positivos/negativos en entornos con ruidos similares a drones (helicópteros, motos, ventiladores).
- Licencia Apache 2.0 permite uso comercial, pero el estado "gated" y la falta de verificación de métricas exigen validación propia antes de producción.
- El modelo no es generativo ni multilingüe; no debe evaluarse con métricas de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.2.0-KTA
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs o demos adicionales en la búsqueda web.
