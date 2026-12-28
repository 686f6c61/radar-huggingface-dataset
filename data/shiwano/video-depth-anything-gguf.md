# shiwano/video-depth-anything-gguf

## Resumen

Video Depth Anything GGUF es un paquete de cuantizaciones en formato GGUF del modelo Video Depth Anything Small, una arquitectura de estimación de profundidad para vídeo desarrollada por ByteDance y publicada por el usuario shiwano para su uso con el motor C++ imaging.cpp. El modelo resuelve el problema de la estimación de profundidad temporalmente consistente en secuencias de vídeo largas, produciendo un mapa de profundidad por fotograma decodificado.

Parte del backbone ViT-S/14 (Small) junto con una cabeza temporal de profundidad, en dos variantes: profundidad métrica (valores Z en metros a lo largo del eje de cámara) y profundidad inversa relativa (con escala y desplazamiento específicos del vídeo). Los ficheros GGUF ocupan entre 57 MiB (F16) y 111 MiB (F32), lo que permite ejecutar inferencia offline en CPU o GPU sin depender de PyTorch.

La relevancia actual reside en que es una de las primeras distribuciones GGUF de un modelo de profundidad para vídeo, lo que facilita su integración en pipelines ligeros de procesamiento audiovisual (con FFmpeg/ffprobe como dependencia externa) y su despliegue en entornos con recursos limitados. El repositorio tiene 574 descargas y fue actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-S/14 con cabeza temporal de profundidad (Video Depth Anything) |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 y F16 (no se ofrecen cuantizaciones enteras como Q4/Q8) |
| Idiomas soportados | no disponible (tarea de vision, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml), generado para imaging.cpp |

## Arquitectura y entrenamiento

El modelo base es Video Depth Anything Small, un ViT-S/14 que actua como codificador por fotograma y se combina con una cabeza temporal de profundidad que impone consistencia entre fotogramas consecutivos. El paquete GGUF contiene tanto el backbone ViT-S/14 como la cabeza temporal; el conversor elimina el token de máscara no utilizado y abrevia los nombres de los tensores temporales. En la conversión F16 se redondean a F16 los pesos lineales y convolucionales, mientras que sesgos, parámetros de normalización y embeddings posicionales permanecen en F32.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La referencia técnica es el artículo "Video Depth Anything: Consistent Depth Estimation for Super-Long Videos" (arXiv:2501.12375), de Sili Chen et al., publicado por ByteDance. Los pesos originales están en formato `.pth` (PyTorch) y se convierten mediante `scripts/convert/video_depth_anything.py` de imaging.cpp, con Python 3.11 o superior, PyTorch y NumPy.

## Capacidades

- Estimación de profundidad densa por fotograma en vídeo, con consistencia temporal a lo largo de la secuencia.
- Dos modos de salida: profundidad métrica (Z en metros respecto al eje de cámara) y profundidad inversa relativa (crece hacia la cámara, con escala y desplazamiento propios del vídeo).
- Generación de un array float32 de forma (altura, anchura, 1) por fotograma decodificado, exportado como ficheros `depth_0.npy` y sucesivos.
- Ejecución offline mediante imaging.cpp y FFmpeg/ffprobe, sin necesidad de PyTorch en inferencia.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni capacidades multilingües.
- No se mencionan capacidades de visión adicionales (segmentación, detección, Optical Flow) más allá de la profundidad.

## Casos de uso

- Reconstrucción 3D de escenas a partir de vídeo: el modelo entrega una profundidad métrica en metros por fotograma, utilizable directamente para generar nubes de puntos o mallas en pipelines de fotogrametría con mínima infraestructura.
- Efectos de desenfoque de fondo en postproducción: la profundidad inversa relativa permite aplicar un bokeh sintético consistente entre fotogramas, evitando el parpadeo típico de estimadores por imagen.
- Control de foco en edición de vídeo: con la salida métrica (Z en metros) es posible fijar el plano de enfoque en una distancia real concreta y mantenerlo estable a lo largo de la toma.
- Navegación de robots o vehículos en entornos de recursos limitados: los ficheros F16 de 57 MiB permiten ejecutar estimación de profundidad en un single-board computer o CPU, con dependencias mínimas (imaging.cpp + FFmpeg).
- Preprocesado para modelos de vídeo generativo: la profundidad por fotograma sirve como condición de control (ControlNet de vídeo) en pipelines de difusión, procesando el vídeo de entrada offline.
- Análisis de vídeo en el borde para detección de obstáculos: la salida en metros simplifica el establecimiento de umbrales de distancia sin calibración adicional del modelo.
- Archivado y análisis masivo de secuencias largas: al ser una conversión ligera, permite procesar bibliotecas completas de vídeo en lote en máquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 111 MiB en F32 y 57 MiB en F16; el consumo total depende de la resolución de los fotogramas y del búfer temporal, pero es bajo en comparación con modelos de lenguaje.
- Cabe en cualquier GPU de consumo (incluidas GTX/RTX antiguas) e incluso en CPU, dado el tamaño de pesos y la naturaleza CNN/ViT Small.
- GPU recomendadas: no se especifican en la información; cualquier GPU con soporte de cómputo en F16 es suficiente. Para procesamiento en lote de vídeo de alta resolución se recominan GPUs con más memoria (RTX 3060 12 GB, RTX 4090, A100) por el búfer de fotogramas.
- Opciones de despliegue: imaging.cpp (motor principal) junto con FFmpeg y ffprobe. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI (son motores orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.
- Para convertir los pesos originales se requiere Python 3.11+, PyTorch y NumPy, pero no es necesario en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/video-depth-anything-gguf | no disponible (repo 0.4 GB) | no disponible | Profundidad en vídeo | Apache 2.0 | GGUF para imaging.cpp |
| depth-anything/Video-Depth-Anything-Small | no disponible | no disponible | Profundidad en vídeo relativa | Apache 2.0 | PyTorch (.pth) |
| depth-anything/Metric-Video-Depth-Anything-Small | no disponible | no disponible | Profundidad métrica en vídeo | Apache 2.0 | PyTorch (.pth) |
| Depth Anything V2 (imagen) | no disponible | no disponible | Profundidad en imagen | Apache 2.0 / otras según variante | PyTorch, ONNX, GGUF comunitario |

La alternativa directa son los pesos originales en PyTorch del mismo modelo base (misma capacidad, distinto formato); la conversión GGUF no cambia el modelo, solo el formato y la precisión. No se dispone de comparativas numéricas de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- Solo se ofrecen F32 y F16; no hay cuantizaciones enteras (Q4, Q8), por lo que la reducción de tamaño es limitada.
- La magnitud de los parámetros no está verificada por el autor; no debe inferirse el tamaño real de los pesos a partir del recuento de parámetros.
- La salida relativa tiene escala y desplazamiento específicos del vídeo, por lo que no es comparable entre secuencias sin postprocesado.
- La salida métrica depende de la calibración interna del modelo; no se garantiza precisión absoluta sin validación en el dominio de aplicación.
- Requiere imaging.cpp con soporte para las arquitecturas `video-depth-anything-small` y `metric-video-depth-anything-small`, además de FFmpeg y ffprobe; no es un GGUF estándar de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de ByteDance Ltd. y se exige atribución (Sili Chen et al., 2025).
- El repositorio tiene 0 likes y 574 descargas, y fue creado el 23 de diciembre de 2026; el soporte de la comunidad es reducido.
- Riesgo de alucinación no aplica como tal al ser una tarea de visión, pero la profundidad puede ser errónea en escenas con superficies reflectantes, transparencias, movimiento rápido o texturas repetitivas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/video-depth-anything-gguf
- Motor imaging.cpp: https://github.com/shiwano/imaging.cpp
- Artículo (arXiv): https://arxiv.org/abs/2501.12375
- Repositorio de referencia: https://github.com/DepthAnything/Video-Depth-Anything/tree/4f5ae23172ba60fd7bc11ef671cca678842c7072
- Modelo base (relativo): https://huggingface.co/depth-anything/Video-Depth-Anything-Small
- Modelo base (métrico): https://huggingface.co/depth-anything/Metric-Video-Depth-Anything-Small
