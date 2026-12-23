# shiwano/video-depth-anything-gguf

## Resumen

`shiwano/video-depth-anything-gguf` es una conversión a formato GGUF del modelo Video Depth Anything Small, desarrollado originalmente por ByteDance y publicado en el repositorio `depth-anything/Video-Depth-Anything-Small`. Se trata de un modelo de estimación de profundidad relativa para vídeo, no de un modelo de lenguaje: su salida es un mapa de profundidad por fotograma, no texto. La conversión la firma el usuario shiwano y está pensada para ejecutarse con `imaging.cpp`, una implementación en C++ con soporte para la arquitectura `video-depth-anything-small` y dependencia de FFmpeg.

El modelo emplea un backbone ViT-S/14 (Vision Transformer Small, parche 14) junto con una cabeza temporal de profundidad, con un total de 29.079.809 parámetros. Genera para cada fotograma decodificado un array float32 de forma (alto, ancho, 1), donde valores mayores indican superficies más cercanas; la escala y el desplazamiento son específicos de cada vídeo. Se distribuye en dos cuantizaciones GGUF (F32 de 111 MiB y F16 de 57 MiB) bajo licencia Apache 2.0.

Es relevante porque permite ejecutar estimación de profundidad consistente en vídeos largos en entornos sin GPU dedicada o con recursos muy limitados, gracias a su tamaño reducido y a la conversión a GGUF/GGML para inferencia en CPU mediante `imaging.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-S/14 con cabeza temporal de profundidad (video-depth-anything-small) |
| Parámetros totales | 29.079.809 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por fotograma; no aplica ventana de texto) |
| Tipos de cuantización | F32 (111 MiB) y F16 (57 MiB); en F16 los pesos lineales y convolucionales se redondean a F16, mientras sesgos, parámetros de normalización y embeddings posicionales permanecen en F32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / GGML |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Video Depth Anything, presentada en el artículo "Video Depth Anything: Consistent Depth Estimation for Super-Long Videos" (arXiv:2501.12375) de Sili Chen et al. (ByteDance). Combina un backbone ViT-S/14 para extraer características espaciales por fotograma con una cabeza temporal que impone consistencia de profundidad a lo largo del tiempo, lo que permite estimar mapas de profundidad coherentes en secuencias de vídeo muy largas. La conversión a GGUF elimina el token de máscara no utilizado y acorta los nombres de los tensores temporales.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o fotogramas, ni sobre el uso de técnicas de ajuste como RLHF o DPO en la información proporcionada. El proceso de conversión documentado se realiza con `scripts/convert/video_depth_anything.py` a partir del checkpoint original `video_depth_anything_vits.pth` (revisión `256875362cff76724b920335dfb4b29dd611f66e`), requiriendo Python 3.11 o superior, PyTorch y NumPy.

## Capacidades

- Estimación de profundidad relativa por fotograma en vídeo, con consistencia temporal.
- Salida por fotograma: array float32 de forma (alto, ancho, 1), donde valores mayores indican superficies más cercanas.
- Procesamiento offline de vídeos mediante `imaging.cpp` y FFmpeg (`ffmpeg` y `ffprobe`).
- Escala y desplazamiento específicos por vídeo (profundidad relativa, no métrica).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento, visión generalista ni audio.

## Casos de uso

- Efectos de profundidad de campo en postproducción de vídeo: el modelo genera un mapa de profundidad por fotograma que permite aplicar desenfoque selectivo o bokeh sintético en edición, aprovechando la consistencia temporal para evitar parpadeo entre fotogramas.
- Reconstrucción 3D aproximada y visión estéreo: los mapas de profundidad por fotograma sirven como entrada para pipelines de reconstrucción de escena, generación de nubes de puntos o síntesis de vistas, al disponer de profundidad relativa coherente en el tiempo.
- Segmentación basada en profundidad: usar el mapa de profundidad para separar primer plano y fondo en tareas de segmentación automática o recorte de sujetos en vídeo, integrable en pipelines con FFmpeg.
- Análisis de escenas en vídeo para robótica o conducción asistida de bajo coste: estimación de proximidad relativa de objetos en secuencias capturadas por cámara monocular, ejecutable en CPU con `imaging.cpp` en dispositivos embebidos.
- Procesamiento por lotes en servidores sin GPU: la versión F16 (57 MiB) permite procesar vídeos largos en máquinas con recursos limitados, con una huella de memoria mínima en comparación con modelos de profundidad de mayor tamaño.
- Herramientas de accesibilidad y descripción de escenas: generar información de profundidad que alimente sistemas de descripción automática de escenas o alertas de proximidad para personas con discapacidad visual, combinando la salida con otros módulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo pesa 111 MiB en F32 y 57 MiB en F16, por lo que la huella de pesos es muy reducida y el consumo dominante será el de los fotogramas decodificados y los mapas de profundidad intermedios.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse con `imaging.cpp` en CPU, por lo que cualquier GPU con soporte de la implementación sería suficiente, aunque no se documenta.
- Cabe en GPU consumer: sí, dado el tamaño reducido de los pesos (decenas de MiB), en cualquier GPU consumer moderna; no obstante, la ruta principal documentada es CPU vía `imaging.cpp`.
- Opciones de despliegue: `imaging.cpp` (CLI `imaging-cli`) con FFmpeg y `ffprobe` como dependencias. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/video-depth-anything-gguf (este) | 29.079.809 | vídeo por fotogramas | profundidad relativa en vídeo | Apache 2.0 | GGUF en Hugging Face |
| depth-anything/Video-Depth-Anything-Small | 29.079.809 (mismo base) | vídeo por fotogramas | profundidad relativa en vídeo | Apache 2.0 | pesos PyTorch originales |
| Otros modelos de profundidad monocular | no disponible | imagen o vídeo | profundidad | variable | no disponible en la información |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base original en PyTorch del que deriva esta conversión.

## Limitaciones y advertencias

- Profundidad relativa, no métrica: la escala y el desplazamiento son específicos de cada vídeo, por lo que no se pueden comparar valores absolutos entre vídeos distintos sin calibración.
- Modelo de visión, no de lenguaje: no admite prompts de texto, tool calling ni razonamiento; no debe evaluarse con benchmarks de LLM.
- Dependencia de `imaging.cpp` y FFmpeg: la conversión está diseñada para esa implementación concreta y la arquitectura `video-depth-anything-small`; otros runtimes GGUF pueden no soportarla.
- Riesgo de artefactos en escenas complejas: como todo estimador monocular de profundidad, puede fallar en superficies reflectantes, transparentes, texturas repetitivas o movimientos rápidos; no se documentan métricas de error en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución; el modelo base es Copyright (2025) ByteDance Ltd. y/o sus filiales, y la conversión debe conservar la atribución correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada; conviene verificar los hashes SHA-256 publicados antes de usarlo en producción.
- No se documentan sesgos específicos ni cobertura de dominios de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/video-depth-anything-gguf
- Modelo base: https://huggingface.co/depth-anything/Video-Depth-Anything-Small
- Checkpoint original: https://huggingface.co/depth-anything/Video-Depth-Anything-Small/blob/256875362cff76724b920335dfb4b29dd611f66e/video_depth_anything_vits.pth
- Artículo: https://arxiv.org/abs/2501.12375
- Implementación de referencia: https://github.com/DepthAnything/Video-Depth-Anything/tree/4f5ae23172ba60fd7bc11ef671cca678842c7072
- Runtime `imaging.cpp`: https://github.com/shiwano/imaging.cpp
