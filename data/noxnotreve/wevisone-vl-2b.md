# NoxNotreve/WeVisOne-VL-2B

## Resumen

WeVisOne-VL-2B es un modelo de visión-lenguaje de 2B parámetros desarrollado por WeChat Vision (Tencent), construido sobre la arquitectura Qwen3-VL. Resuelve tareas de comprensión visual estructurada: detección de objetos, referencias visuales, point-grounding, conteo de instancias y OCR, devolviendo las coordenadas como texto estructurado mediante tokens numéricos del `<0>` al `<1000>` (milésimas del ancho y alto de la imagen). El repositorio aquí descrito es una conversión del modelo original al formato LiteRT-LM, realizada por NoxNotreve con litert-torch 0.10.0, orientada a inferencia en dispositivo (on-device).

La conversión es relevante porque permite ejecutar un VLM de 2B parámetros en hardware móvil y de consumo sin infraestructura de servidor: el archivo int8 ocupa 2,9 GB y el f16 4,9 GB, con latencias medidas de 1,26 s hasta el primer token y 21,1 tokens/s en un Galaxy S26 (GPU), o 13,58 s y 8,0 tokens/s en un Pixel 8a (CPU). El contexto está limitado a 2.048 tokens para prompt y respuesta, y el modelo procesa una sola imagen por inferencia.

La conversión no incluye el decodificador de píxeles de 9,5M parámetros del modelo original, por lo que no realiza segmentación ni matting. La licencia es Apache 2.0 tanto en el original como en la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen3-VL (decoder de 28 capas + vision encoder + adaptador visual) |
| Parametros totales | 2B (aproximado, según denominación del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | int8 (decoder y token embedder) + float16 (vision encoder y adaptador); float16 completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos archivos: int8 y f16 |

## Arquitectura y entrenamiento

El modelo original es un VLM de la familia Qwen3-VL con un decoder de 28 capas, un vision encoder y un adaptador que proyecta las características visuales al espacio del lenguaje. La conversión a LiteRT-LM empaqueta en un único archivo el vision encoder, el adaptador, el token embedder y el decoder, junto con el `tokenizer.json` original. Los dos archivos publicados comparten los mismos bytes en el encoder y el adaptador; solo difieren en la precisión del decoder y del embedder. El tipo de modelo declarado es `fast_vlm`, con soporte para una sola imagen por inferencia.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de RLHF o DPO. La model card de la conversión no detalla el proceso de entrenamiento del modelo base; esa información correspondería a la model card de `tencent/WeVisOne-VL-2B`, no incluida en la información proporcionada. La innovación técnica destacable es la propia conversión a LiteRT-LM con cuantización mixta (int8 en decoder, fp16 en visión) y la representación de coordenadas como tokens de texto del `<0>` al `<1000>`, lo que permite tratar la detección y el point-grounding como generación de texto estructurado.

## Capacidades

- Detección de objetos: devuelve cajas delimitadoras como tokens de coordenadas `<0>`–`<1000>` relativos al ancho y alto de la imagen.
- Comprensión de expresiones referenciales (referring-expression comprehension): localiza el objeto descrito en lenguaje natural.
- Point-grounding: señala puntos concretos de la imagen mediante coordenadas.
- Conteo de objetos: cuenta instancias de una categoría presente en la imagen.
- OCR: extracción de texto presente en la imagen.
- Generación de texto e image-text-to-text: responde preguntas sobre el contenido de una imagen.
- Salida estructurada: las cajas y puntos se emiten como texto con etiquetas `ref` y `box`, lo que facilita su parseo.
- No soporta segmentación ni matting (requiere el decodificador de píxeles del modelo original, ausente en la conversión).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Detección de objetos en aplicaciones móviles: el archivo int8 (2,9 GB) cabe en un smartphone de gama alta y permite detectar y localizar objetos en una foto de 512 × 512 sin conexión, con 1,26 s hasta el primer token en un Galaxy S26.
- Asistencia a personas con discapacidad visual: el modelo puede describir la presencia y posición de objetos en una escena capturada por la cámara del teléfono, devolviendo coordenadas que una app puede convertir en indicaciones de audio.
- Digitalización de documentos con OCR en dispositivo: extracción de texto de imágenes de documentos sin enviar datos a un servidor, útil en entornos con requisitos de privacidad.
- Inventario y conteo automatizado: conteo de instancias (por ejemplo, vehículos en una imagen aérea o productos en una estantería) mediante la capacidad de object-counting, con salida estructurada fácil de integrar en un pipeline.
- Control de calidad industrial en el borde: localización de piezas o defectos en imágenes de cámara mediante referring-expression comprehension, ejecutando el modelo en una Mac o en un dispositivo con GPU.
- Anotación asistida de datasets: generación automática de cajas delimitadoras y puntos para preetiquetar imágenes que luego se revisan manualmente, acelerando la creación de datasets de visión.
- Búsqueda visual por descripción: localización de un objeto descrito en lenguaje natural dentro de una imagen (por ejemplo, "el camión y la grúa") para sistemas de búsqueda o filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona mediciones de latencia y throughput en hardware concreto:

| Dispositivo | Archivo | TTFT | Throughput | Memoria pico |
|---|---|---:|---:|---:|
| Galaxy S26 (GPU) | int8 | 1,26 s | 21,1 tok/s | 2,70 GB |
| Galaxy S26 (GPU) | f16 | 1,54 s | 12,9 tok/s | 6,86–6,90 GB |
| Pixel 8a (CPU) | int8 | 13,58 s | 8,0 tok/s | no disponible |
| Mac M4 Max (GPU) | int8 | 0,29 s | 113,3 tok/s | 3,85 GB |
| Mac M4 Max (GPU) | f16 | 0,30 s | 81,4 tok/s | 8,0 GB |
| Mac M4 Max (CPU) | int8 | 4,64 s | 26,8 tok/s | no disponible |
| Mac M4 Max (CPU) | f16 | 4,85 s | 12,6 tok/s | no disponible |

En cuanto a fidelidad respecto al modelo PyTorch original: de 44 puntos en 29 preguntas de test, el archivo f16 reproduce 35 en el Galaxy S26 (GPU) y el int8 reproduce 28.

## Requisitos de hardware

- VRAM/memoria estimada: int8 ≈ 2,9 GB de pesos (2,70 GB de pico en Galaxy S26 GPU, 3,85 GB en Mac M4 Max GPU); f16 ≈ 4,9 GB de pesos (6,9 GB en Galaxy S26 GPU, 8,0 GB en Mac M4 Max GPU).
- GPU recomendadas: GPU integrada de Galaxy S26, GPU de Mac M4 Max; en servidor no se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, el archivo int8 cabe en móviles de gama alta y en Macs con GPU integrada; el f16 requiere al menos ~7 GB y no se inició en un Pixel 8a de 8 GB.
- Opciones de despliegue: LiteRT-LM 0.18.1 (comando `litert-lm run`), con backends `--backend gpu|cpu` y `--vision-backend gpu|cpu`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks. En CPU del Pixel 8a, 13,58 s hasta el primer token y 8,0 tok/s; en Mac M4 Max GPU, 0,29 s y 113,3 tok/s con int8.
- Preprocesado obligatorio: rotar según EXIF y redimensionar a 512 × 512 con filtro BICUBIC de Pillow, sin padding ni recorte, y enviar como PNG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---:|---|---|---|
| WeVisOne-VL-2B (esta conversión) | 2B | 2.048 | LiteRT-LM on-device | Apache 2.0 | Detección, point-grounding, conteo, OCR; sin segmentación |
| tencent/WeVisOne-VL-2B (original) | 2B | no disponible | PyTorch | Apache 2.0 | Incluye decodificador de píxeles de 9,5M para segmentación |
| Alternativas de VLM on-device de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (VLM de ~2B para despliegue en dispositivo) en la documentación aportada.

## Limitaciones y advertencias

- No realiza segmentación ni matting: carece del decodificador de píxeles de 9,5M parámetros del modelo original.
- Contexto limitado a 2.048 tokens para prompt y respuesta, insuficiente para conversaciones largas o documentos extensos.
- Procesa una sola imagen por inferencia (tipo `fast_vlm`).
- El preprocesado es crítico: hay que aplicar la orientación EXIF y redimensionar a 512 × 512 con BICUBIC; otras formas de redimensionar (escalado de bitmap de Android, JPEG comprimido a 512 × 512) no se probaron y pueden degradar las respuestas.
- Las mediciones del archivo int8 se realizaron antes del 2026-11-10 sobre archivos anteriores con los mismos pesos; no se han repetido sobre el archivo actual.
- En CPU, las coordenadas del archivo int8 varían unos pocos milésimos entre ejecuciones.
- El archivo f16 no se inició en un Pixel 8a de 8 GB; el int8 no se inició en la GPU de ese teléfono por falta de memoria libre.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/NoxNotreve/WeVisOne-VL-2B
- Modelo base original: https://huggingface.co/tencent/WeVisOne-VL-2B
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Imagen de ejemplo NASA KSC-08pd3809: https://images-assets.nasa.gov/image/KSC-08pd3809/KSC-08pd3809~orig.jpg
