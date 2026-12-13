# tphakala/BirdNET-v3.0-Models

## Resumen

BirdNET v3.0 Models es un repositorio de modelos de clasificación acústica de aves derivados de BirdNET+ V3.0, el clasificador bioacústico desarrollado por el K. Lisa Yang Center for Conservation Bioacoustics (Universidad de Cornell), la Universidad Técnica de Chemnitz y el Museum für Naturkunde Berlin. El autor del repositorio, tphakala, distribuye una conversión a ONNX nativo para GPU y un catálogo de recortes regionales del modelo completo, bajo licencia CC BY-SA 4.0.

El modelo resuelve la identificación automática de especies de aves a partir de audio: recibe ventanas de 5 segundos a 32 kHz y devuelve un vector de predicciones sobre 11.560 especies junto con un embedding de 1280 dimensiones. La innovación principal del repositorio es sustituir el operador ONNX `STFT` del export original por una `Conv1d` matemáticamente equivalente, lo que permite ejecutar el grafo en ONNX Runtime CPU, OpenVINO, CUDA y TensorRT, algo imposible con el export de serie.

La relevancia práctica está en el catálogo regional: al restringir las cabezas de clasificación al conjunto de especies de una región, el consumo de memoria cae aproximadamente un 67 % (de 685 MB a 229 MB en una Raspberry Pi 5) manteniendo resultados numéricamente idénticos en las especies conservadas. Esto habilita detectores siempre activos en teléfonos y placas de placa única. Se trata de una developer preview 3.1 orientada a investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-S como backbone convolucional con clasificador de tres cabezas |
| Parametros totales | no disponible (el clasificador de tres cabezas concentra aproximadamente el 80 % de los parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio crudo `[batch, 160000]` muestras (5 s a 32 kHz) |
| Tipos de cuantizacion | FP32 y FP16; int8-arm no se distribuye para v3.0 |
| Idiomas soportados | no aplica (clasificación de audio, no texto); etiquetas de especies en inglés |
| Licencia | CC BY-SA 4.0, con restricciones adicionales de uso aceptable (prohibición de caza furtiva y uso militar) |
| Formato de pesos | ONNX (`_fp32.onnx`, `_fp16.onnx`) con ficheros de etiquetas e índices en texto |
| Clases de salida | 11.560 especies (modelo completo); entre 422 y 559 clases en los recortes regionales mostrados |
| Salidas | `predictions [batch, 11560]` y `embeddings [batch, 1280]` |
| Tamaño del repositorio | 16,7 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNetV2-S seguido de un clasificador de tres cabezas que cubre 11.560 especies. La arquitectura se basa en Kahl et al. (2021) y Lasseck (2018). El front-end log-mel del export original de BirdNET se calcula con el operador ONNX `STFT`; en esta conversión se reemplaza por una `Conv1d` que implementa el enmarcado y la DFT con ventana de forma matemáticamente equivalente, de modo que el grafo completo es compatible con ONNX Runtime CPU, OpenVINO (x86 e Intel GPU), CUDA y TensorRT. Un único modelo sirve para CPU y GPU, sin builds separados.

No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o ajuste por preferencias, algo por otra parte poco habitual en clasificación acústica. Los modelos base de la preview los distribuye el equipo de BirdNET en Zenodo; la conversión a ONNX nativo para GPU y el recorte regional son obra derivada del autor del repositorio. Los conjuntos de especies de cada región provienen del filtro de rango BirdNET Geomodel v3.0 (las ~800 especies con mayor probabilidad de ocurrencia más un núcleo cosmopolita), usando las mismas teselas que el catálogo regional de Perch v2.

## Capacidades

- Clasificación acústica de aves sobre 11.560 especies a partir de ventanas de 5 segundos a 32 kHz.
- Extracción de embeddings de 1280 dimensiones por ventana, útiles para búsqueda por similitud, clustering o modelos posteriores.
- Inferencia en CPU (ONNX Runtime y OpenVINO), GPU NVIDIA (CUDA y TensorRT) e Intel GPU mediante un único grafo ONNX.
- Catálogo de recortes regionales que restringen la salida a las especies de una zona geográfica concreta, con resultados idénticos al modelo completo en las especies conservadas (diferencia absoluta máxima inferior a 1e-6).
- Compatibilidad de búfer con Perch v2: ambos clasificadores aceptan la misma ventana de 5 s a 32 kHz, lo que permite alimentarlos con la misma señal.
- No soporta tool calling, razonamiento multi-paso, generación de texto ni capacidades multimodales más allá del audio.

## Casos de uso

- Monitorización de biodiversidad en campo: despliegue del recorte regional FP32 en una Raspberry Pi 5 con OpenVINO (128 ms por ventana de 5 s, 229 MB de RAM pico) para registrar especies de forma continua en una estación de escucha remota.
- Detección siempre activa en teléfonos y placas de placa única: el recorte regional reduce el consumo de memoria un 67 % frente al modelo completo, lo que hace viable mantener el clasificador en segundo plano durante jornadas completas.
- Estudios de fenología y migración: el modelo completo con 11.560 clases permite procesar grabaciones de localizaciones no previstas sin necesidad de conocer de antemano la avifauna local.
- Análisis por lotes en servidores con GPU: con TensorRT y FP16, el batching ofrece aproximadamente 1,5 veces más rendimiento a tamaño de lote 8, adecuado para procesar archivos de audio históricos de gran volumen.
- Filtrado y anotación de datasets bioacústicos: los embeddings de 1280 dimensiones permiten agrupar segmentos por similitud acústica y priorizar la revisión manual.
- Sistemas de alerta temprana en x86: con OpenVINO sobre un i7-1260P el modelo completo tarda 70 ms por ventana, suficiente para detección en tiempo real en un portátil o mini-PC.
- Investigación comparativa de clasificadores: al compartir formato de entrada con Perch v2, permite ejecutar ambos modelos sobre el mismo búfer y comparar predicciones en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, top-1, etc.) en la información disponible. Sí se incluyen mediciones de latencia y memoria del autor (lote 1, ventana de 5 s):

| Dispositivo | Completo FP32 | Regional FP32 (nórdico) | RAM pico completo / regional |
|---|---:|---:|---:|
| Raspberry Pi 5, OpenVINO | 168 ms | 128 ms | no disponible |
| Raspberry Pi 5, ORT 4 hilos | 363 ms | 253 ms | 685 MB / 229 MB |
| Raspberry Pi 4B, ORT 4 hilos | 874 ms | 743 ms | 688 MB / 236 MB |
| x86 i7-1260P, ORT 4 hilos | 70 ms | 59 ms | no disponible |

OpenVINO es aproximadamente 2,2 veces más rápido que ONNX Runtime en Raspberry Pi 5. El batching solo aporta mejoras en GPU (unas 1,5 veces a lote 8 en FP16); en CPU conviene usar lote 1.

## Requisitos de hardware

- RAM pico: 685 MB con el modelo completo FP32 en Raspberry Pi 5; 229 MB con el recorte regional nórdico FP32.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA o TensorRT para FP16; Intel GPU mediante OpenVINO.
- Consumer GPU: el modelo completo FP32 ocupa 557 MB en disco y el FP16 279 MB, por lo que cabe holgadamente en cualquier GPU de consumo con unos pocos GB de VRAM; los recortes regionales rondan los 135-140 MB en FP32.
- CPU: funciona en x86 y ARM; en Raspberry Pi 4B el modelo completo tarda 874 ms por ventana con ORT a 4 hilos.
- Despliegue: ONNX Runtime (CPU y CUDA), OpenVINO (x86 e Intel GPU), TensorRT. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Advertencia de precisión: FP16 es una palanca de tamaño de descarga, no de velocidad en CPU; en x86 y ARM es igual o más lento que FP32 y en Raspberry Pi 4 consume más RAM. Para dispositivos con poca memoria conviene un modelo regional FP32.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BirdNET v3.0 (este repositorio) | EfficientNetV2-S + 3 cabezas | 11.560 (completo); 422-559 (regional) | 5 s a 32 kHz | CC BY-SA 4.0 con uso aceptable | ONNX en Hugging Face |
| BirdNET+ V3.0 (original) | EfficientNetV2-S + 3 cabezas | 11.560 | 5 s a 32 kHz | Apache-2.0 | Repositorio `tphakala/BirdNET-Plus-V3.0`; base en Zenodo |
| Perch v2 | no disponible en la información | no disponible | 5 s a 32 kHz | no disponible | Catálogo regional con teselas equivalentes |

El export original de BirdNET no puede ejecutarse en GPU ni en OpenVINO por el operador `STFT`; este repositorio lo corrige manteniendo equivalencia matemática.

## Limitaciones y advertencias

- Es una developer preview 3.1 destinada a investigación y evaluación, no a producción sin validación previa.
- La licencia CC BY-SA 4.0 exige compartir las obras derivadas bajo la misma licencia; además, `TERMS_OF_USE.txt` prohíbe explícitamente usos relacionados con caza furtiva y aplicaciones militares.
- Los recortes regionales no emiten especies fuera de su región: en ubicaciones atípicas o con especies introducidas pueden perder detecciones que el modelo completo sí haría.
- El modelo está entrenado para vocalizaciones de aves; no se documenta su comportamiento con otras clases de sonido ni con audio degradado.
- No se han publicado métricas de precisión en la información disponible, por lo que no es posible cuantificar la tasa de falsos positivos o negativos.
- FP16 no aporta ventajas en CPU y puede aumentar el uso de memoria en dispositivos ARM de gama baja.
- El repositorio incluye ficheros de la preview 4 (`birdnet-v3.0-preview4-...`, `LICENSE-preview4.md`, `ACCEPTABLE_USE-preview4.md`) que ya no figuran en `models.json`; conviene no confundirlos con la preview 3.1 documentada.
- El tamaño del repositorio (16,7 GB) obliga a descargar selectivamente las variantes y regiones necesarias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tphakala/BirdNET-v3.0-Models
- BirdNET+ V3.0 (modelo publicado, Apache-2.0): https://huggingface.co/tphakala/BirdNET-Plus-V3.0
- Sitio oficial de BirdNET: https://birdnet.cornell.edu/
- Referencia: Kahl et al. (2021)
- Referencia: Lasseck (2018)
- Modelos base distribuidos por el equipo de BirdNET en Zenodo: no disponible (URL no incluida en la información proporcionada)
