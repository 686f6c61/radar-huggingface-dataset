# qualcomm/Depth-Anything-V2

## Resumen

Depth-Anything-V2 es un modelo de estimacion de profundidad monoculo (depth estimation) desarrollado originalmente por el equipo de investigacion de ByteDance y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con chips Snapdragon y Dragonwing. El modelo toma una imagen RGB como entrada y genera un mapa de profundidad denso por pixel, resolviendo el problema de reconstruir la estructura tridimensional de una escena a partir de una unica vista bidimensional.

La version publicada por Qualcomm corresponde al checkpoint DepthAnything_V2_Small, con 24,7 millones de parametros y una resolucion de entrada de 518x518 pixeles. Qualcomm no distribuye los pesos originales en formato PyTorch, sino artefactos pre-exportados a ONNX, QNN_DLC y TFLite, compilados y perfilados mediante Qualcomm AI Hub Workbench para ejecutarse prioritariamente en la NPU (Hexagon) de los SoCs de la compania.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar estimacion de profundidad densa en tiempo real en dispositivos moviles y de borde, con latencias que van desde los 13,8 ms en el Snapdragon 8 Elite Extreme Gen 6 hasta los 72,8 ms en el Snapdragon 8 Gen 1, sin necesidad de GPU dedicada ni de conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv2 (ViT-Small) y cabeza de decodificacion DPT para depth estimation |
| Parametros totales | 24,7 M (checkpoint DepthAnything_V2_Small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 518x518 px) |
| Tipos de cuantizacion | float (FP), w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite (no se distribuyen safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Depth Anything V2: un backbone transformer tipo ViT-Small preentrenado con DINOv2, seguido de un decodificador DPT (Dense Prediction Transformer) que fusiona caracteristicas multiescala para producir un mapa de profundidad a resolucion de entrada (518x518). La innovacion principal de Depth Anything V2 respecto a su predecesor es el uso de datos de entrenamiento exclusivamente sinteticos (imagenes generadas por motores de renderizado con profundidad perfecta) combinados con pseudo-etiquetas de alta calidad sobre imagenes reales, lo que reduce el ruido de los datos y mejora la generalizacion. El entrenamiento original incluye una fase de destilacion desde un modelo profesor de mayor tamano.

Qualcomm no aporta detalles adicionales sobre el dataset, el numero de tokens de entrenamiento ni sobre si se aplico RLHF o DPO (no aplica a un modelo de vision). La contribucion de Qualcomm se limita al proceso de exportacion y optimizacion: compilacion via QAIRT 2.51, cuantizacion w8a16 y perfilado en NPU. El modelo original se documenta en el paper arXiv:2406.09414.

## Capacidades

- Estimacion de profundidad densa por pixel a partir de una imagen RGB de 518x518.
- Generacion de mapas de profundidad relativa (no metrica absoluta en la version Small estandar).
- Inferencia en tiempo real en NPU de SoCs Qualcomm (Hexagon).
- Ejecucion offline en dispositivo, sin dependencia de nube.
- Soporte de cuantizacion w8a16 para reducir latencia y memoria.
- Exportacion a multiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking ni de procesamiento de audio o video.

## Casos de uso

- Realidad aumentada movil: insertar objetos virtuales en una escena capturada por la camara del telefono, usando el mapa de profundidad para ocluir correctamente los elementos virtuales detras de objetos reales. La latencia de 13-25 ms en Snapdragon 8 Elite permite seguimiento en tiempo real a 30-60 FPS.
- Fotografia computacional: generar efectos de desenfoque de fondo (bokeh) y retratos con profundidad de campo simulada en aplicaciones de camara, aprovechando la NPU para procesar cada fotograma sin calentar el dispositivo.
- Robotica de bajo consumo: navegacion de robots moviles o drones equipados con SoCs Qualcomm Dragonwing (QCS8550, IQ-8275), donde el modelo aporta percepcion de profundidad a 27-52 ms por frame sin GPU dedicada.
- Escaneo 3D y reconstruccion: generar mapas de profundidad por frame para pipelines de fotogrametria o SLAM monoculo en dispositivos de borde, reduciendo el coste frente a sensores LiDAR.
- Asistencia a la conduccion (ADAS de bajo coste): estimacion de distancia a obstaculos en dashcams o sistemas de alerta basados en Snapdragon Ride, con la salvedad de que la profundidad es relativa y requiere calibracion.
- Accesibilidad: descripcion de escenas y orientacion espacial para personas con discapacidad visual, combinando el mapa de profundidad con modulos de deteccion de objetos en el mismo SoC.
- Preprocesado en pipelines de vision por computador: generar profundidad como caracteristica auxiliar para segmentacion, deteccion o síntesis de vistas novel en aplicaciones de e-commerce (prueba virtual de productos).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (como NYUv2, KITTI o Sintel) para este checkpoint. Si se publican metricas de latencia y memoria por dispositivo:

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 13,812 | 5 - 379 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 22,907 | 2 - 386 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 11,867 | 3 - 421 | NPU |
| Snapdragon X2 Elite | ONNX | float | 20,956 | 5 - 5 | NPU |
| Snapdragon X Elite | ONNX | float | 44,980 | 48 - 48 | NPU |
| Snapdragon 8 Gen 3 | ONNX | float | 34,164 | 0 - 490 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 72,863 | 0 - 507 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 52,468 | 2 - 9 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 44,505 | 0 - 55 | NPU |

No se han publicado resultados de benchmarks de calidad de profundidad (AbsRel, RMSE, delta1) en la informacion disponible.

## Requisitos de hardware

- VRAM/model size: 94,3 MB en float para el checkpoint Small; la cuantizacion w8a16 reduce el peso de los pesos a aproximadamente la mitad.
- Memoria pico en inferencia: entre 2 MB y 514 MB segun chipset y precision (ver tabla de rendimiento).
- GPU recomendadas: no aplica en el contexto Qualcomm; el modelo esta optimizado para NPU Hexagon. En un PC convencional puede ejecutarse via ONNX Runtime en CPU o GPU generica, pero sin las optimizaciones de QAIRT.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM si se ejecuta el ONNX float (94 MB de pesos + activaciones), aunque el objetivo del repo es el despliegue en dispositivo.
- Opciones de despliegue: Qualcomm AI Hub Workbench, QAIRT 2.51, ONNX Runtime 1.30.0, TFLite, QNN_DLC. No se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia: 13,8-72,9 ms por inferencia en float; 11,4-85,4 ms en w8a16, segun el SoC.
- Throughput estimado: entre 14 y 72 inferencias por segundo en float en los chips mas recientes (8 Elite Extreme Gen 6 y 8 Elite Gen 5), y entre 12 y 33 en w8a16 en la mayoria de chips moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything-V2 Small (Qualcomm) | 24,7 M | 518x518 | no aplica | MIT | ONNX/QNN/TFLite en HF |
| Depth-Anything-V2 Small (original ByteDance) | 24,7 M | 518x518 | no aplica | MIT (codigo) / Apache-2.0 (pesos, segun repo original) | PyTorch en HF |
| MiDaS Small | ~6,2 M | 384x384 | no aplica | MIT | PyTorch en HF |
| MiDaS v3.1 (DPT-Hybrid) | ~123 M | 384x384 | no aplica | MIT | PyTorch en HF |

La ventaja del paquete de Qualcomm frente al checkpoint original es la disponibilidad de artefactos compilados y perfilados para NPU, con latencias medidas. Frente a MiDaS, Depth-Anything-V2 Small ofrece mejor generalizacion gracias al entrenamiento con datos sinteticos y pseudo-etiquetas, a costa de un mayor numero de parametros (24,7 M frente a 6,2 M del MiDaS Small).

## Limitaciones y advertencias

- La profundidad es relativa, no metrica absoluta; para aplicaciones que requieran distancias en metros es necesario calibrar o usar variantes metricas (Depth Anything V2 Metric).
- El checkpoint es la variante Small; las variantes Base y Large del modelo original ofrecen mayor calidad pero no estan incluidas en este repo.
- El modelo esta optimizado exclusivamente para hardware Qualcomm; en otros dispositivos se pierde la aceleracion por NPU y las latencias publicadas no son representativas.
- No se distribuyen pesos en safetensors ni GGUF; quien necesite PyTorch debe acudir al repositorio original de ByteDance/HuggingFace.
- Riesgo de alucinacion en regiones con texturas repetitivas, superficies reflectantes o transparencias, donde la estimacion monoculo es ambigua.
- Sesgos potenciales heredados del dataset de entrenamiento sintetico y de las pseudo-etiquetas: puede fallar en escenas con iluminacion extrema, dominios muy distintos (medico, aereo) o condiciones climaticas adversas.
- Licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los artefactos de QAIRT y del SDK de Qualcomm AI Hub, que pueden tener terminos adicionales.
- No apto para tareas de lenguaje, razonamiento o agentes; es un modelo puramente de vision.
- La model card no documenta el proceso de cuantizacion w8a16 en detalle; conviene validar la perdida de precision en el dominio de aplicacion antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Depth-Anything-V2
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/depth_anything_v2
- Repositorio GitHub de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/depth_anything_v2
- Paper Depth Anything V2: https://arxiv.org/abs/2406.09414
- Implementacion en HuggingFace Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/depth_anything
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
