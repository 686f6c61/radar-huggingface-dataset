# VeroLM/VFI-S

## Resumen

VFI-S (VFI-Small) es una red neuronal de muy pequeño tamaño (621.863 parámetros, unos 2,5 MB de pesos) desarrollada por VeroLM para interpolación de fotogramas y supermuestreo temporal en contenido renderizado. No es un modelo de lenguaje: es un modelo de imagen a imagen con dos cabezas especializadas, una de superresolución temporal 2x (SR) que parte de color, profundidad, vectores de movimiento y jitter, y otra de generación de fotogramas intermedios (FG) guiada por vectores de movimiento. Se distribuye a través de la librería transformers con código personalizado (`trust_remote_code=True`).

El modelo se entrena desde cero sobre el dataset `Arm/neural-graphics-dataset` y combina una U-Net con bloques estilo NAFNet y un cuello de botella con dos bloques RWKV espaciales (WKV bidireccional) a resolución 1/8. La versión publicada son los pesos EMA en el paso 51.607 de un entrenamiento previsto de 60.000, por lo que el autor la describe explícitamente como un modelo de investigación y no como sustituto de DLSS, FSR o un interpolador de vídeo de propósito general.

Su relevancia es doble: por un lado, demuestra que una red de menos de un millón de parámetros puede aportar ganancias medibles (del orden de 4 dB de PSNR sobre bilineal en escenas estáticas con jitter) cuando dispone de estado temporal y vectores de movimiento exactos; por otro, documenta con detalle sus modos de fallo (movimiento rápido, vídeo de cámara real, tiempos distintos del punto medio), lo que lo convierte en una referencia útil para quienes investigan reconstrucción temporal en pipelines de renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con bloques NAFNet + cuello de botella con 2 bloques RWKV espaciales (WKV bidireccional) a 1/8 de resolución; dos cabezas (SR y FG) |
| Parametros totales | 621.863 (SR: 592.742; FG: 29.121) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el estado temporal es un mapa de 16 canales por píxel) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other, con nombre "see-license-section" y enlace al fichero LICENSE del repositorio |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La cabeza SR (592.742 parámetros) es una U-Net con canales 40/64/96/128 y bloques de estilo NAFNet. En el cuello de botella, a 1/8 de resolución, incorpora dos bloques RWKV espaciales con WKV bidireccional. Además mantiene un estado temporal consistente en un mapa de 16 canales por píxel que se deforma con los vectores de movimiento y se controla mediante compuertas. La cabeza FG (29.121 parámetros) es mucho más ligera: calcula un flujo residual y una máscara de mezcla, y deforma las imágenes después de `pixel_unshuffle`, es decir, a media resolución, lo que según el autor penaliza la nitidez.

El entrenamiento parte de cero sobre el dataset `Arm/neural-graphics-dataset`. La model card no detalla el número de tokens ni la composición exacta del dataset, ni menciona fases de RLHF o DPO (no aplicables a este tipo de modelo). La cabeza FG se entrenó únicamente con `tau=0.5`, lo que restringe la generación al punto medio entre dos fotogramas. La implementación de referencia del WKV bidireccional es cuadrática en memoria respecto a la longitud temporal (O(T²)), por lo que la función `upscale` opera por teselas de 128x128 en baja resolución. Los pesos publicados son los EMA en el paso 51.607 de 60.000.

## Capacidades

- Supermuestreo temporal 2x (cabeza SR) a partir de color en RGB lineal, profundidad, vectores de movimiento y jitter, con salida a resolución duplicada.
- Generación de fotograma intermedio (cabeza FG) entre dos fotogramas sRGB en [0, 1], guiada por vectores de movimiento.
- Procesamiento de secuencias temporales con estado recurrente por píxel deformado por movimiento.
- Scripts de inferencia sobre vídeo (`inference_video.py` con factores 2, 4 u 8, e `inference_sr.py` experimental) y cuaderno `notebook.ipynb`.
- Integración con transformers mediante `AutoModel` y código personalizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo thinking, visión semántica ni audio.

## Casos de uso

- Reconstrucción temporal en pipelines de renderizado: la cabeza SR puede duplicar la resolución temporal de fotogramas con jitter en escenas estáticas o de movimiento lento, donde el estado temporal aporta unos 4 dB de PSNR sobre bilineal en las pruebas del autor.
- Investigación en reconstrucción de señales temporales: el modelo sirve como referencia mínima (0,62 M de parámetros) para estudiar el efecto de vectores de movimiento, profundidad y jitter en tareas de supermuestreo.
- Prototipado de interpolación de fotogramas en herramientas de autor: la cabeza FG permite generar el fotograma medio entre dos imágenes con vectores de movimiento conocidos, útil para experimentos controlados con `tau=0.5`.
- Docencia y divulgación: su tamaño reducido (2,5 MB) y su arquitectura híbrida U-Net + RWKV lo hacen adecuado para explicar estado temporal, deformación por flujo y atención lineal en cursos de visión por computador.
- Evaluación comparativa de baselines: los scripts `eval/evaluate.py` y `eval_results.json` permiten reproducir las tablas de PSNR/SSIM frente a bilineal, bicúbica y warp-only en escenas sintéticas.
- Pruebas de integración en transformers: sirve para validar flujos de `trust_remote_code`, carga de safetensors y modelos de imagen a imagen con cabezas múltiples en entornos de CI.
- Análisis de sensibilidad a convenciones de entrada: útil para estudiar cómo afectan las convenciones de profundidad y jitter (el autor advierte que el modelo es muy sensible a ellas) antes de portar el enfoque a datos propios.

## Benchmarks y rendimiento

Todas las cifras son PSNR en dB / SSIM tras tonemapping de Reinhard y gamma, sobre escenas sintéticas (fotos con fondo en paneo y un disco con movimiento independiente, vectores de movimiento exactos), no sobre contenido de juego renderizado ni sobre la distribución de entrenamiento. La profundidad es constante porque las escenas no tienen profundidad real.

Supermuestreo 2x, octavo fotograma de una secuencia, entrada con jitter y muestreo por puntos:

| Movimiento (px/fotograma) | Bilineal | Bicubica | VFI-S |
|---|---|---|---|
| 0 | 29,11 / 0,875 | 28,11 / 0,858 | **33,03 / 0,912** |
| 1 | 29,00 / 0,874 | 27,94 / 0,854 | **32,99 / 0,921** |
| 3 | **29,15 / 0,874** | 28,08 / 0,853 | 28,87 / 0,789 |
| 8 | **29,35 / 0,880** | 28,26 / 0,859 | 20,35 / 0,506 |

Supermuestreo 2x con entrada reducida por área:

| Movimiento (px/fotograma) | Bilineal | Bicubica | VFI-S |
|---|---|---|---|
| 0 | 32,59 / 0,938 | **34,03 / 0,953** | 32,62 / 0,895 |
| 1 | 32,61 / 0,939 | **34,10 / 0,955** | 32,56 / 0,918 |
| 3 | 32,73 / 0,940 | **34,17 / 0,955** | 28,74 / 0,788 |
| 8 | 33,17 / 0,941 | **34,57 / 0,955** | 20,42 / 0,505 |

Generación de fotograma intermedio ("warp only" es deformación por vectores de movimiento de ambos fotogramas y promediado, sin red):

| Movimiento (px/fotograma) | Promedio | Warp only | VFI-S |
|---|---|---|---|
| 1 | 33,04 / 0,946 | **38,02 / 0,990** | 34,33 / 0,946 |
| 3 | 24,72 / 0,694 | **32,59 / 0,974** | 31,73 / 0,928 |
| 8 | 19,98 / 0,488 | 27,44 / **0,942** | **28,41** / 0,917 |
| 16 | 17,47 / 0,428 | 22,84 / **0,889** | **23,15** / 0,844 |

Vídeo de cámara real (un clip de tráfico de 640x480 a 10 fps, flujo óptico DIS de OpenCV):

| Tarea | Baseline | VFI-S |
|---|---|---|
| Reconstruir un fotograma oculto a partir de sus vecinos (92 muestras), PSNR | warp only: **26,32** (mezcla de fotogramas: 23,51; repetición: 21,70) | 26,02 |
| Escalado 2x de una copia reducida (5 secuencias), PSNR | bicúbica: **34,86** | 27,37 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 621.863 parámetros y unos 2,5 MB de pesos, el modelo cabe holgadamente en cualquier GPU consumer, y la memoria dominante será la de las activaciones y el estado temporal.
- GPU recomendadas: cualquier GPU con soporte de PyTorch; el autor no publica recomendaciones específicas (A100, H100, RTX 4090 u otras).
- Cabe en GPU consumer: sí, por tamaño de pesos; la limitación práctica es la implementación O(T²) del WKV bidireccional, que obliga a procesar en teselas de 128x128 en baja resolución.
- Opciones de despliegue: transformers con `trust_remote_code=True`, los scripts `inference_video.py` e `inference_sr.py` (requieren ffmpeg en el PATH) y el cuaderno `notebook.ipynb`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VFI-S | 621.863 | Teselas de 128x128 en baja resolución; estado temporal de 16 canales por píxel | Ver tablas de benchmarks (PSNR/SSIM) | other ("see-license-section") | Hugging Face (VeroLM/VFI-S) |
| Bilineal / bicubica (baselines clásicos) | 0 | No aplica | Inferiores a VFI-S en escenas estáticas con jitter; superiores en movimiento rápido y en vídeo real | No aplica | Implementadas en bibliotecas estándar |
| Warp only (baseline sin red) | 0 | No aplica | Mejor que VFI-S en generación de fotograma intermedio con movimiento bajo y medio; peor con movimiento alto (8-16 px/fotograma) | No aplica | Implementación propia sencilla |
| DLSS / FSR | no disponible | no disponible | No comparable directamente: el autor indica que VFI-S no es un sustituto | Propietaria | Comercial |

No se dispone de datos de otros modelos neuronales de interpolación de fotogramas comparables en la información proporcionada.

## Limitaciones y advertencias

- Movimiento rápido en superresolución: aparición de ghosting, desenfoque y colapso del rendimiento (por ejemplo, 20,35 dB de PSNR a 8 px/fotograma frente a 29,35 dB de bilineal).
- Generación de fotogramas con movimiento pequeño: la cabeza FG deforma tras `pixel_unshuffle`, a media resolución, lo que reduce la nitidez; "warp only" la supera en movimiento de 1 y 3 px/fotograma.
- Solo entrena con `tau=0.5`: otros tiempos distintos del punto medio producen artefactos punteados.
- Vídeo de cámara real: sin vectores de movimiento de motor, profundidad ni jitter; el autor desaconseja usar la cabeza SR en ese contexto. En el clip de tráfico, a 2 fps de entrada los coches en movimiento se funden o desaparecen.
- Fotogramas grandes: la implementación de referencia del WKV bidireccional es O(T²) en memoria, por lo que hay que trabajar por teselas de 128x128.
- Sensibilidad alta a las convenciones de profundidad y jitter; el autor recomienda verificarlas sobre datos propios antes de usarlo.
- Es un modelo de investigación, no un sustituto de DLSS, FSR ni de un interpolador de vídeo de propósito general.
- Licencia "other" con nombre "see-license-section": es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- No hay datos publicados sobre sesgos, alucinación o comportamiento multilingüe porque no es un modelo de lenguaje; no se han publicado resultados de benchmarks fuera de las tablas anteriores en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeroLM/VFI-S
- Fichero de licencia: https://huggingface.co/VeroLM/VFI-S/blob/main/LICENSE
- Cuaderno de ejemplo: https://huggingface.co/VeroLM/VFI-S/blob/main/notebook.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/Arm/neural-graphics-dataset
- Repositorio del modelo (clon con scripts de inferencia y evaluación): https://huggingface.co/VeroLM/VFI-S (incluye `inference_video.py`, `inference_sr.py` y `eval/evaluate.py`)
