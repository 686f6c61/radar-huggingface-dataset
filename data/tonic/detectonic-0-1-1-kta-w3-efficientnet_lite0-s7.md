# Tonic/detectonic-0.1.1-KTA-w3-efficientnet_lite0-s7

## Resumen

detectonic-0.1.1-KTA-w3-efficientnet_lite0-s7 es un clasificador de audio especializado en la deteccion de drones (C-UAS, counter-unmanned aerial systems) y en la deteccion de palabras de activacion acusticas (wake words). Lo desarrolla el usuario Tonic y se distribuye como un artefacto ONNX optimizado para inferencia en el borde, no como un modelo de lenguaje generativo. La nomenclatura de la version indica la variante "w3" con backbone EfficientNet-Lite0 y un tamano de ventana de analisis de 5 segundos (s7 seria el identificador de split o configuracion).

El modelo se construye sobre detectonic-0.1.0-KTA mediante cuantizacion, y forma parte de la familia detectonic orientada a despliegue en dispositivos de baja potencia (edge AI). Su relevancia practica esta en la deteccion temprana de drones por firma acustica, un caso de uso creciente en seguridad perimetral, proteccion de infraestructuras criticas y defensa.

La licencia es Apache 2.0, pero el acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se dispone de informacion sobre idiomas ni sobre arquitectura mas alla del backbone declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio con backbone EfficientNet-Lite0 (según nomenclatura del ID) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de analisis de 5 s ("windows_5s") |
| Tipos de cuantizacion | modelo derivado por cuantizacion de detectonic-0.1.0-KTA (precision exacta no disponible) |
| Idiomas soportados | no disponible (clasificacion acustica, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion via onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del backbone EfficientNet-Lite0 indicado en el identificador y de la tarea de clasificacion de audio. EfficientNet-Lite0 es una variante compacta de EfficientNet pensada para movil y borde, lo que encaja con la orientacion edge-ai del modelo. El modelo trabaja sobre ventanas de audio de 5 segundos, segun el nombre del split de validacion ("windows_5s validation").

El modelo se ha obtenido por cuantizacion a partir de detectonic-0.1.0-KTA, y se entrena/evalua sobre el dataset Tonic/unified-drone-acoustic-cuas. No se dispone de informacion sobre numero de horas de audio, composicion del dataset, tecnicas de aumento de datos ni sobre si se aplico destilacion, poda o ajuste fino adicional. Tampoco hay datos sobre el proceso de cuantizacion (post-training o quantization-aware training).

## Capacidades

- Clasificacion de audio binaria/multiclase para deteccion de drones por firma acustica.
- Deteccion de palabras de activacion acusticas (acoustic wake), segun la metrica "wake_duty_cycle" y "heldout_wake_F1".
- Inferencia en el borde mediante ONNX Runtime, sin dependencia de GPU de datacenter.
- Orientado a sistemas C-UAS (counter-unmanned aerial systems).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes.
- Capacidades multilingues: no aplica (audio, no texto).

## Casos de uso

- Seguridad perimetral en infraestructuras criticas: desplegar el clasificador en nodos de audio de bajo consumo para alertar de la presencia de drones cerca de aeropuertos, subestaciones o plantas industriales, aprovechando su formato ONNX y su backbone ligero.
- Proteccion de eventos y recintos: integracion en sensores acusticos distribuidos que filtran falsos positivos antes de escalar a un operador humano.
- Deteccion de wake words en dispositivos empotrados: usar la capacidad de "acoustic wake" para activar un asistente o un sistema de grabacion solo cuando se pronuncia la palabra clave, reduciendo consumo y envio de datos.
- Monitorizacion de flotas de drones civiles: detectar intrusiones de drones no autorizados en zonas de operacion controladas (agricultura, logistica) mediante sensores acusticos de bajo coste.
- Complemento a sensores RF/radar en sistemas C-UAS: fusionar la firma acustica con otras modalidades para reducir falsos positivos en entornos urbanos ruidosos.
- Investigacion en clasificacion acustica: servir como baseline cuantizado y reproducible sobre el dataset unified-drone-acoustic-cuas para comparar tecnicas de deteccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Dataset / split | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0.9973 |
| wake_duty_cycle | windows_5s validation | 0.7772 |
| heldout_wake_F1 | windows_5s validation | 0.0000 |

Advertencia: el valor de heldout_wake_F1 es 0, lo que sugiere que la capacidad de deteccion de wake words no generaliza fuera del conjunto de validacion. El F1 de 0.9973 en validacion debe interpretarse con cautela al no estar verificado y al no disponerse de resultados en un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ser un EfficientNet-Lite0 cuantizado y en ONNX, la huella esperada es de decenas de MB, apta para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060 o superior) sobra para inferencia por lotes.
- Cabe en GPU consumer: si, y en la mayoria de SoC de borde (ARM, Raspberry Pi, Jetson Nano o superior) segun el runtime ONNX disponible.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), con posibles exportaciones a TensorRT o ejecucion via runtime movil de ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion acustica de drones ni de wake words, y no se dispone de datos de rendimiento de alternativas para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El benchmark heldout_wake_F1 es 0.0000, lo que indica que la deteccion de wake words no generaliza al conjunto held-out; no debe asumirse esa capacidad en produccion sin validacion propia.
- Los resultados del model-index no estan verificados por un tercero.
- No se dispone de informacion sobre sesgos, dominio acustico de entrenamiento ni robustez frente a ruido, reverberacion o condiciones meteorologicas.
- Al ser un clasificador acustico, la precision dependera fuertemente del microfono, la distancia y el entorno; requiere calibracion por despliegue.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento ni tareas multimodales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos adicionales del gated access antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-efficientnet_lite0-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs ni repositorios adicionales en la busqueda web proporcionada (los resultados devueltos no estan relacionados con el modelo).
