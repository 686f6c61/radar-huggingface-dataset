# Tonic/detectonic-2-KTA-w9-AIMD-i224

## Resumen

detectonic-2-KTA-w9-AIMD-i224 es un modelo de clasificacion de audio orientado a la deteccion acustica de drones en entornos de contramedidas (C-UAS, counter-unmanned aerial systems). Lo desarrolla el autor Tonic y forma parte de la familia detectonic, una linea de clasificadores de audio ligeros disenados para ejecutarse en dispositivos de borde (edge), como microcontroladores ESP32. El modelo resuelve el problema de detectar la firma acustica de un dron y clasificar el sonido en una ventana de audio de 5 segundos, combinando una etapa de "wake" (deteccion de presencia) con clasificacion.

La variante w9-AIMD-i224 se distribuye en formatos ONNX y TFLite, lo que permite su despliegue con onnxruntime en plataformas embebidas. Deriva del modelo base detectonic-0.2.0-KTA-w8-multih-i224 mediante un proceso de cuantizacion, y su acceso esta restringido en Hugging Face (requiere aceptar condiciones). Es relevante para proyectos de seguridad, vigilancia acustica y sistemas de alerta temprana de bajo consumo que necesitan inferencia local sin conexion.

El modelo se entrena sobre los conjuntos de datos unified-drone-acoustic-cuas-v2 y v2p1, y declara una licencia Apache 2.0. Su tamano de repositorio es practicamente nulo (0.0 GB reportados), coherente con un modelo compacto pensado para inferencia en el borde mas que para servidores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio (familia detectonic, variante w9-AIMD); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (ventanas de audio de 5 s segun el dataset de validacion) |
| Tipos de cuantizacion | Variante cuantizada derivada de w8-multih; cuantizacion w9-AIMD (detalles no disponibles) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (tags: onnxruntime, tflite, onnx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un clasificador de audio de la familia detectonic, en su variante w9 con esquema AIMD (probablemente control adaptativo de tasa o de umbral, aunque la model card no lo especifica). El modelo base es detectonic-0.2.0-KTA-w8-multih-i224, del que esta version deriva mediante cuantizacion, y se distribuye en ONNX y TFLite para inferencia en el borde.

El entrenamiento se realizo sobre los datasets Tonic/unified-drone-acoustic-cuas-v2 y Tonic/unified-drone-acoustic-cuas-v2p1, orientados a la deteccion acustica de drones en escenarios C-UAS. No se dispone de informacion sobre el numero de tokens o muestras, la composicion exacta del dataset, ni sobre el uso de tecnicas de ajuste fino como RLHF o DPO. La innovacion destacable es la combinacion de una etapa de "wake" (deteccion de actividad de dron) con clasificacion, y la orientacion a despliegue en microcontroladores de bajo consumo.

## Capacidades

- Clasificacion de audio en ventanas de 5 segundos para deteccion de drones.
- Etapa de "wake" o deteccion de presencia acustica de dron (wake detection).
- Clasificacion de sonido asociada a la deteccion (sound classification).
- Inferencia en el borde mediante ONNX Runtime y TFLite.
- Orientado a dispositivos de bajo consumo (tags: esp32, edge-ai).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes; es un modelo puramente de clasificacion de audio.
- Capacidades multilingues: no aplica ni disponible.

## Casos de uso

- Vigilancia acustica perimetral: el modelo puede desplegarse en nodos ESP32 con microfonos para detectar la firma acustica de drones y emitir alertas locales, gracias a su formato TFLite y bajo consumo.
- Sistemas C-UAS de alerta temprana: integrado en una red de sensores acusticos, permite activar etapas posteriores (opticas, RF) solo cuando se detecta un dron, reduciendo consumo y falsos positivos.
- Seguridad en infraestructuras criticas: aeropuertos, plantas energeticas o recintos penitenciarios pueden usar el modelo para monitorizar el espacio aereo cercano mediante audio.
- Proteccion de privacidad en entornos urbanos: al ejecutarse localmente en el dispositivo, evita enviar audio a la nube, lo que facilita cumplimiento normativo.
- Investigacion en bioacustica y ruido: sirve como base para experimentos de clasificacion de eventos sonoros con ventanas de 5 s en plataformas embebidas.
- Prototipado rapido con onnxruntime: permite validar pipelines de deteccion acustica en portatiles o Raspberry Pi antes de portar a hardware final.
- Monitorizacion de flotas de drones en entornos controlados: puede emplearse para detectar presencia no autorizada en zonas de exclusión aerea.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (unified-drone-acoustic-cuas-v2p1) | 0.9681 |
| wake_duty_cycle | windows_5s validation | 0.7083 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de heldout_wake_F1 igual a 0 es un dato llamativo que conviene interpretar con cautela: podria reflejar un fallo de generalizacion en el conjunto retenido de wake o una particularidad de la metrica declarada.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano de repositorio reportado (0.0 GB) y los formatos ONNX/TFLite, se trata de un modelo muy compacto apto para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se documentan requisitos de GPU.
- Cabe en GPU de consumo: si, aunque no es necesario; el objetivo es el despliegue en microcontroladores (ESP32) y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime, TFLite (incluido TFLite Micro para microcontroladores), y potencialmente conversiones a otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion acustica de drones en la documentacion proporcionada. No disponible.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso inmediato en produccion.
- El resultado heldout_wake_F1 = 0 sugiere posibles problemas de generalizacion en la deteccion de wake fuera del conjunto de validacion; debe validarse en el dominio objetivo.
- Metricas no verificadas: los resultados del model-index estan declarados por el autor y no han sido comprobados de forma independiente.
- Entrenado sobre un dataset especifico (unified-drone-acoustic-cuas-v2/v2p1); su rendimiento puede degradarse ante tipos de dron, condiciones acusticas o entornos no representados.
- Riesgo de falsos positivos y negativos en entornos con ruido urbano, viento o sonidos similares.
- No es un modelo de lenguaje ni multimodal: no ofrece generacion de texto, razonamiento ni tool calling.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la condicion de acceso gated y las posibles restricciones adicionales del autor.
- La informacion tecnica publica es escasa (parametros, arquitectura, contexto), lo que dificulta una evaluacion completa antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-2-KTA-w9-AIMD-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w8-multih-i224
- Dataset v2: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Dataset v2p1: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- No se encontraron papers, blogs ni repositorios adicionales en la busqueda web realizada.
