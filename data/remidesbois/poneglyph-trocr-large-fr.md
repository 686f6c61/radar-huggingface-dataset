# Remidesbois/poneglyph-trocr-large-fr

## Resumen

Poneglyph TrOCR Large French es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto de manga en francés, desarrollado por Remidesbois. Se trata de un ajuste fino del checkpoint `microsoft/trocr-large-printed` sobre un conjunto de datos propio de recortes de bocadillos y rótulos, y resuelve el problema de transcribir regiones de texto ya recortadas en páginas de cómic japonés traducido al francés, un dominio donde los OCR genéricos suelen fallar por tipografías estilizadas, ruido de tramado y fondos no uniformes.

El modelo emplea la arquitectura `VisionEncoderDecoderModel` de TrOCR: un codificador ViT-Large de 24 capas con parches de 16×16 sobre imágenes de 384×384 píxeles, y un decodificador autorregresivo de 12 capas con atención cruzada sobre las características visuales. Suma 609.169.409 parámetros en precisión F32 y utiliza el tokenizador BPE a nivel de byte de TrOCR con un vocabulario de 50.265 entradas.

Es relevante ahora porque ofrece una alternativa ligera y de licencia MIT para pipelines de traducción y digitalización de manga, con pesos en safetensors y exportaciones ONNX incluidas, y porque reporta un CER del 1,16 % y un WER del 4,19 % sobre una partición de test de 963 muestras. El modelo no realiza detección de layout ni de bocadillos: solo lee una región previamente recortada, por lo que debe combinarse con un detector de burbujas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (ViT-Large encoder + TrOCR decoder) |
| Parametros totales | 609.169.409 (F32 safetensors) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 posiciones maximas en el decodificador; `max_length=64` por defecto en generacion |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors F32 y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (F32) y ONNX |

## Arquitectura y entrenamiento

El codificador es un ViT de estilo Large con 24 capas, 16 cabezas de atención, dimensión oculta 1024, FFN de 4096 y parches de 16×16 sobre entradas RGB de 384×384 normalizadas con media y desviación 0,5. El decodificador tiene 12 capas, 16 cabezas, `d_model` 1024, FFN de 4096 con activación ReLU, embeddings escalados sin layer-norm de embedding, posiciones sinusoidales con máximo de 1024 y atención cruzada de dimensión 1024. El vocabulario es de 50.265 tokens con embeddings de palabra no atados y tokens especiales `<s>`=0, `<pad>`=1 y `</s>`=2.

El ajuste fino parte de `microsoft/trocr-large-printed` con batch efectivo de 24 (8 × 3 pasos de acumulación de gradiente), tasa de aprendizaje 1e-5, scheduler coseno con 10 % de warm-up, label smoothing de 0,1 y weight decay de 0,05. Se registran 19 épocas y 3.052 pasos de optimizador (161 pasos por época) en unos 5.390 segundos. El conjunto de entrenamiento tiene 3.851 muestras y el de test 963, aunque no se documenta la procedencia de las imágenes, el procedimiento de recorte y anotación, ni la política de partición por página, volumen o capítulo. La pérdida agregada de entrenamiento con label smoothing es 1,7467 y se estabiliza cerca de 1,45, por lo que no es comparable con la del modelo base. No se documenta si el checkpoint exportado corresponde al mejor paso por CER o al paso final.

## Capacidades

- Reconocimiento de texto impreso en francés sobre regiones de imagen previamente recortadas (una región por llamada).
- Transcripción de tipografías estilizadas propias del manga, incluyendo mayúsculas sostenidas y signos de puntuación franceses.
- Generación de texto condicionada a imagen con decodificación por búsqueda en haz (4 haces por defecto, máximo 64 tokens, `early_stopping=true`).
- Exportación ONNX para despliegue fuera de PyTorch.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento ni etiquetas think.
- No procesa audio ni vídeo.
- No realiza detección de layout, segmentación de bocadillos ni OCR a nivel de página completa.

## Casos de uso

- Digitalización de tomos de manga en francés: se detectan los bocadillos con un modelo aparte (por ejemplo, el propio `poneglyph-readernet` del mismo autor) y se pasa cada recorte al OCR para obtener el texto plano indexable.
- Traducción automática asistida: la transcripción en francés alimenta un pipeline de traducción a otro idioma; el CER del 1,16 % reduce la propagación de errores al traductor.
- Creación de corpus paralelos imagen-texto: el modelo permite alinear recortes con transcripciones para entrenar o evaluar otros sistemas de OCR o de traducción de cómic.
- Accesibilidad: generación de subtítulos y descripciones de los bocadillos para lectores con discapacidad visual, integrada en un lector de cómic digital.
- Control de calidad editorial: comparación automática entre el texto impreso en la edición francesa y el texto original de la obra para detectar erratas o discrepancias en la localización.
- Búsqueda dentro de catálogos de cómic: indexación full-text de páginas escaneadas para permitir búsquedas por diálogo o por personaje en bibliotecas digitales.
- Extracción de datos para investigación: análisis de frecuencia léxica, registro y estilo en corpus de manga francófono a partir de los recortes transcritos.

## Benchmarks y rendimiento

Resultados reportados en `training_summary.txt` sobre la partición de test de 963 muestras (la misma que se usa para evaluación por época durante el entrenamiento):

| Paso (epoca) | Eval loss | CER | WER |
| ---: | ---: | ---: | ---: |
| 160 (1) | 2,2912 | 0,07763 | 0,22439 |
| 321 (2) | 1,8527 | 0,02792 | 0,08463 |
| 482 (3) | 1,7213 | 0,01894 | 0,05880 |
| 964 (6) | 1,6281 | 0,01353 | 0,04449 |
| 1.767 (11) | 1,5916 | 0,01192 | 0,04240 |
| 2.249 (14, reportado) | 1,5842 | 0,01164 | 0,04188 |
| 3.052 (19, final) | 1,5856 | 0,01309 | 0,04641 |

La ejecución inicial (2026-02-27) alcanzó un CER mínimo de 0,01833 en el paso 1.082 y un CER final de 0,01866 con WER 0,06358 y eval loss 1,6508. El modelo hermano `poneglyph-trocr-base-fr` reporta CER 0,03739 y WER 0,10695 sobre su partición de 465 muestras, pero se desconoce el solapamiento entre particiones, por lo que la comparación no es concluyente. No se ha medido el modelo base `microsoft/trocr-large-printed` sin ajustar sobre estos datos, y no hay baseline externo publicado en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: unos 2,5 GB solo para pesos (609 M × 4 bytes), más activaciones y memoria del codificador ViT para imágenes de 384×384; en la práctica, entre 3 y 4 GB con batch pequeño.
- En FP16/BF16: aproximadamente 1,3 GB de pesos, con un consumo total estimado de 2 a 3 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM. Cabe en consumer GPU como RTX 3060, RTX 4060, RTX 4070, RTX 4090; en entornos de servidor, A100, H100, L4 o T4 son suficientes y quedan sobredimensionadas para una sola instancia.
- Despliegue: `transformers` con PyTorch, exportación ONNX Runtime (incluida en el repo), y servidores compatibles con `endpoints_compatible`. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al ser un modelo visión-lenguaje encoder-decoder de OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph TrOCR Large FR | 609 M | 1024 posiciones (64 tokens de salida) | 1,16 % (test propio, 963 muestras) | MIT | Hugging Face, safetensors + ONNX |
| poneglyph-trocr-base-fr | no disponible (variante base de TrOCR) | no disponible | 3,74 % (test propio, 465 muestras) | no disponible en la informacion | Hugging Face |
| microsoft/trocr-large-printed | 558 M aprox. (TrOCR Large estandar) | 1024 posiciones | no medido sobre estos datos | MIT | Hugging Face |
| poneglyph-firered-ocr-fr | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparación directa entre Poneglyph Large y Base no es fiable porque las particiones de test difieren y se desconoce su solapamiento. El modelo base de Microsoft no ha sido evaluado sobre el corpus de manga francés en el repositorio.

## Limitaciones y advertencias

- El modelo solo procesa regiones de texto ya recortadas; no detecta bocadillos ni layout de página, por lo que requiere un detector previo.
- El conjunto de evaluación se usó también para monitorización y probablemente para selección de checkpoint, de modo que el CER del 1,16 % es una estimación optimista del rendimiento sobre datos no vistos.
- La variación de CER entre épocas tras la época 10 es de aproximadamente ±0,001, similar a las diferencias entre checkpoints; comparaciones por debajo de 0,1 puntos porcentuales no son significativas.
- No se documenta la normalización aplicada al cálculo de CER y WER, lo que dificulta la reproducibilidad de las métricas.
- No se documenta la procedencia de las imágenes, el procedimiento de anotación ni la política de partición, y se desconoce si hay solapamiento con la partición usada por el modelo base.
- El modelo está entrenado exclusivamente para francés; el rendimiento en otros idiomas, incluido el español, no está caracterizado.
- Riesgo de alucinación inherente a los decodificadores autorregresivos: puede generar texto plausible que no aparece en la imagen, especialmente en recortes con ruido, tramado o tipografías muy degradadas.
- No se han publicado análisis de sesgos; al tratarse de un OCR, el sesgo relevante es el de cobertura tipográfica y de dominio (manga francés), no el de contenido generado.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo base `microsoft/trocr-large-printed` debe verificarse por separado si se redistribuye.
- El repositorio ocupa 9,8 GB, en parte por las exportaciones ONNX duplicadas; conviene descargar solo los artefactos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Modelo base: https://huggingface.co/microsoft/trocr-large-printed
- Modelo hermano (variante base): https://huggingface.co/Remidesbois/poneglyph-trocr-base-fr
- Modelo relacionado FireRed OCR FR: https://huggingface.co/Remidesbois/poneglyph-firered-ocr-fr
- Modelo relacionado Readernet (detección): https://huggingface.co/Remidesbois/poneglyph-readernet
