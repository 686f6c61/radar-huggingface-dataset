# Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42-i224

## Resumen

Detectonic 0.1.2 es un clasificador de audio de pequeno tamano disenado para la deteccion acustica de drones en el contexto de sistemas C-UAS (counter-unmanned aircraft systems). Lo desarrolla el usuario Tonic y se distribuye como un modelo derivado (fine-tuning cuantizado) de la version 0.1.1, que a su vez empleaba una arquitectura SqueezeNet 1.1. En esta version se sustituye el backbone por MobileNetV2 con factor de expansion 0.5, se entrena con la semilla 42 y se exporta a formatos ONNX y TFLite para su ejecucion en dispositivos de borde.

El modelo resuelve dos tareas acusticas complementarias: una funcion de "wake" (activacion) y una clasificacion de sonido propiamente dicha, orientadas a un pipeline de deteccion de drones con bajo consumo energetico. Su relevancia radica en el enfoque edge-first: pesos cuantizados a 4 bits (w4), compatibilidad con onnxruntime y TFLite, y una latencia declarada de aproximadamente 4,8 segundos en un ESP32-S3, lo que lo situa en el segmento de microcontroladores y dispositivos empotrados mas que en el de servidores.

Se trata de un modelo de vision/clasificacion de audio, no un modelo de lenguaje: no genera texto ni mantiene conversaciones. Su utilidad practica esta en sistemas de vigilancia acustica, alerta temprana y monitorizacion de espacios aereos de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (width multiplier 0.5) adaptada a clasificacion de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventanas de audio de 5 s segun el dataset de validacion) |
| Tipos de cuantizacion | pesos a 4 bits (w4), exportacion ONNX y TFLite |
| Idiomas soportados | no aplica (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 y se reentrena con un backbone MobileNetV2 x0.5, semilla 42 y entrada de 224 (i224). La nomenclatura del identificador (KTA, w4, s42, i224) indica el dataset o tarea KTA, cuantizacion a 4 bits, semilla 42 y resolucion de entrada 224. La arquitectura es una red convolucional ligera, no un transformer ni un modelo de lenguaje, por lo que no dispone de atencion ni de contexto textual.

El entrenamiento utiliza el dataset Tonic/unified-drone-acoustic-cuas, con ventanas de audio de 5 segundos para la validacion. El modelo incorpora una etapa de "wake" (deteccion de activacion) seguida de clasificacion de sonido, lo que sugiere un diseno de dos fases para reducir el consumo energetico en dispositivos de borde. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de audio binaria/multiclase orientada a la deteccion de drones (C-UAS).
- Funcion de wake (activacion) para reducir el computo en reposo.
- Clasificacion de sonido tras la activacion.
- Ejecucion en dispositivos de borde: ONNX Runtime y TFLite.
- Compatibilidad con microcontroladores (referencia a ESP32).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Vigilancia acustica perimetral: el modelo se ejecuta en un ESP32-S3 y activa una alerta cuando detecta el patron acustico de un dron, con una latencia declarada de unos 4,8 s, adecuada para alerta temprana en instalaciones criticas.
- Monitorizacion de espacios aereos de bajo coste: despliegue en nodos TFLite distribuidos que clasifican sonido ambiental y reportan eventos de dron a un servidor central.
- Sistemas C-UAS empotrados: integracion en estaciones de contramedidas que necesitan un primer filtro acustico antes de activar sensores mas costosos (radar, RF).
- Ahorro energetico en sensores remotos: la etapa de wake permite mantener el dispositivo en bajo consumo y solo despertar el clasificador completo cuando hay indicios de dron.
- Prototipado en investigacion acustica: uso como baseline cuantizado para comparar arquitecturas ligeras (SqueezeNet vs MobileNetV2) en tareas de deteccion de drones.
- Educacion y demostraciones: ejemplo de pipeline completo de audio classification con exportacion ONNX/TFLite en entornos docentes.
- Filtrado de falsos positivos en sistemas de seguridad: clasificacion de sonidos ambientales para descartar ruidos no relacionados con drones.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 | 0.9979 |
| wake_duty_cycle | 0.6482 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 4799.4 |

El valor de heldout_wake_F1 igual a 0 es notable y sugiere que el modelo no generaliza la tarea de wake a datos no vistos, lo que debe tenerse en cuenta antes de usarlo en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y microcontroladores.
- GPU recomendadas: no aplica; no requiere GPU para inferencia.
- Cabe en GPU consumer: si, aunque su objetivo es el borde.
- Opciones de despliegue: ONNX Runtime, TFLite, y potencialmente llama.cpp/Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: latencia declarada de 4799,4 ms en ESP32-S3; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detectonic 0.1.2 (este) | no disponible | no aplica | F1 0.9979 (val), heldout F1 0 | Apache 2.0 | gated en HF |
| Detectonic 0.1.1 (base) | no disponible | no aplica | no disponible | Apache 2.0 | HF |
| SqueezeNet 1.1 (backbone previo) | ~1,24 M | no aplica | no disponible | BSD | publico |

No se dispone de comparativas con otros modelos de deteccion acustica de drones en la informacion proporcionada.

## Limitaciones y advertencias

- El valor heldout_wake_F1 = 0 indica una posible falta de generalizacion de la tarea de wake; riesgoso en produccion sin validacion adicional.
- Modelo de audio, no linguistico: no procesa texto ni mantiene conversaciones.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia del dataset de entrenamiento.
- Riesgo de falsos positivos y negativos en entornos con ruido acustico variable.
- Latencia de ~4,8 s en ESP32-S3 puede ser insuficiente para aplicaciones de tiempo real estricto.
- No se dispone de informacion sobre sesgos acusticos, composicion del dataset ni condiciones de grabacion.
- El modelo es una version cuantizada a 4 bits: puede degradarse el rendimiento respecto al modelo en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
