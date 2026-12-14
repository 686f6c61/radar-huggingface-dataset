# sumergoconicio/Clairvoyance-2b

## Resumen

Clairvoyance-2b es un modelo multimodal de entrada cualquiera y salida de texto desarrollado por el usuario sumergoconicio a partir de LiquidAI/LFM3-VL-2B. Combina el backbone de lenguaje y visión de LFM3-VL-2B con el encoder de audio Conformer de LFM3-Omni-2B, de modo que acepta texto, imágenes, vídeo y voz a 16 kHz en un único checkpoint de 2,04 mil millones de parámetros. Su propuesta es ofrecer un proveedor único de inferencia útil (chat general, razonamiento, transcripción de voz, OCR y decisiones multimodales calibradas) sobre unos pesos base compartidos.

La innovación técnica principal es que el 100% de los pesos de lenguaje y visión se mantienen congelados y bit a bit idénticos al modelo base, mientras que solo se entrenan los 6 tensores del proyector de audio (5,77 M de parámetros, un 0,28% del total) sobre el corpus de voz VoxPopuli. El resultado es un modelo que preserva exactamente el comportamiento de texto y visión del original y añade transcripción de voz con una degradación mínima respecto a LFM3-Omni-2B.

El proyecto Clairvoyance se plantea además como una familia de LoRAs ligeros y desmontables (typed-decisions, ocr-bbox, english-transcription) que se acoplan al modelo base sin deriva, de forma que un único modelo cargado actúa como proveedor de inferencia para varias tareas, con comportamiento idéntico al original cuando el adaptador está desconectado. Es relevante para despliegues en el borde (edge) por su tamaño compacto y su soporte de GGUF, ONNX Runtime, llama.cpp y MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LFM3-VL-2B) con encoder de audio Conformer de 17 capas |
| Parámetros totales | 2.040 M (1.728,80 M lenguaje + 189,10 M visión + 115,34 M audio + 5,77 M proyector de audio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors), F16 y Q8_0 (GGUF), Q8F16 (ONNX), BF16 y 8 bits (MLX) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | Safetensors (BF16), GGUF, ONNX, MLX |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B (commit 2c4698d3), del que conserva íntegros y congelados el backbone de lenguaje (1.728,80 M de parámetros) y la torre de visión con su proyector (189,10 M). A ese esqueleto se le injerta el encoder de audio Conformer de 17 capas de LiquidAI/LFM3-Omni-2B (commit c01718a5, 115,34 M de parámetros), omitiendo por completo su decodificador de salida de voz (stack TTS). Únicamente se entrena el proyector MLP de audio, compuesto por 6 tensores y 5.772.800 parámetros, sobre el dataset facebook/voxpopuli (commit 42f01879) durante 2 épocadas con maestro en FP32.

La verificación reportada por el autor indica que cada peso de texto, razonamiento y visión coincide bit a bit con LFM3-VL-2B: en pruebas deterministas de texto e imagen en PyTorch BF16 y llama.cpp Q8_0 la divergencia de logits es de 0.0. El alineamiento del proyector de audio redujo el WER en Q8_0 del 111,47% al 16,52% sobre 300 clips reservados, con 285 victorias de 300. Aunque el entrenamiento usó pares puros de transcripción, el backbone congelado es capaz de razonar sobre preguntas habladas dentro de bloques think (etiquetas think). El modelo incluye además un conjunto de LoRAs desmontables distribudos en PyTorch PEFT, GGUF, ONNX Runtime y MLX.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento paso a paso opcional (etiquetas think).
- Comprensión de imágenes y vídeo, heredada bit a bit de LFM3-VL-2B.
- Entrada de voz a 16 kHz con transcripción automática (ASR) en inglés, con WER competitivo frente a LFM3-Omni-2B.
- Razonamiento sobre preguntas habladas: el backbone procesa audio transcrito dentro de bloques think.
- Capacidades multimodales de entrada cualquiera y salida de texto (any-to-any en pipeline, aunque la salida es siempre texto).
- LoRA typed-decisions para decisiones multimodales calibradas (choice, noul, score, triaje de mensajes y estimación de dificultad/confianza).
- LoRA ocr-bbox para OCR en Markdown con bounding boxes normalizados 0..1000, tablas, HTML y texto plano.
- LoRA english-transcription para limpieza de transcripciones ASR (disfluencias, puntuación, mayúsculas y formato de dictado).
- Soporte multilingüe declarado en 17 idiomas, si bien el entrenamiento de audio se limita al inglés.
- Compatibilidad con tool calling y function calling: no confirmada explícitamente en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo acepta audio a 16 kHz y devuelve texto; combinado con el LoRA english-transcription puede limpiar disfluencias y aplicar puntuación y mayúsculas para actas listas para revisión.
- Captura de conocimiento multimodal: un mismo modelo procesa una imagen de una pizarra, un vídeo corto y una nota de voz, y genera un resumen textual unificado, lo que simplifica arquitecturas que antes requerían varios modelos especializados.
- OCR estructurado en producción: con el LoRA ocr-bbox, extrae Markdown con bounding boxes normalizados, tablas y HTML de documentos escaneados, útil para digitalización de facturas o formularios con preservación de layout.
- Triaje de mensajes y atención al cliente: el LoRA typed-decisions permite clasificar mensajes, puntuar opciones y estimar dificultad o confianza, lo que facilita el enrutado automático a agentes humanos o a respuestas automáticas.
- Asistente de accesibilidad: transcripción de voz a texto y descripción de imágenes o vídeo en un único checkpoint de 2B, desplegable en dispositivos con recursos limitados.
- Inferencia en el borde: al distribuirse en GGUF Q8_0, ONNX y MLX, puede ejecutarse en portátiles, equipos Apple Silicon o dispositivos embebidos para tareas de transcripción y OCR sin conexión.
- Moderación y análisis de contenido audiovisual: combinación de comprensión de vídeo e imagen con decisiones calibradas para clasificar o puntuar contenido de forma automática.

## Benchmarks y rendimiento

| Capacidad / Cohorte | Splice sin alinear (paso 0) | Clairvoyance-2b (v1) | Referencia |
|---|---|---|---|
| Texto y razonamiento con etiquetas think | Preservado | Bit-exacto (0.0 de diferencia de logits) | LiquidAI/LFM3-VL-2B |
| Comprensión de imagen y vídeo | Preservado | Bit-exacto (0.0 de diferencia de logits) | LiquidAI/LFM3-VL-2B |
| VoxPopuli en_accented/test (100 hablantes L2 no vistos, Q8_0) | 119,55% WER | 15,62% WER | 15,34% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| VoxPopuli en/test (100 clips, Q8_0) | 153,13% WER | 12,61% WER | 6,82% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| Transcripción de entidades fuera de distribución (100 clips, Q8_0) | 55,12% WER | 21,97% WER | 7,22% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| Suite combinada de 300 clips de voz (llama.cpp Q8_0) | 111,47% WER | 16,52% WER (285/300 victorias) | 10,26% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| NLL en test reservado (2.141 clips, 58.896 tokens) | 1,8105 (66,58% acc) | 0,4921 (88,37% acc) | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 2,04B parámetros, por lo que en BF16 requiere aproximadamente 4 GB solo para pesos, más overhead de activaciones y del encoder de audio. Conviene medir en el hardware objetivo.
- GPU recomendadas: para BF16, GPU con al menos 8-12 GB de VRAM (RTX 3090, RTX 4090, A10, L4). Para Q8_0 en llama.cpp, cabe en GPUs consumer de 8 GB o incluso menos.
- Cabe en GPU consumer: sí, en formato Q8_0 o MLX 8 bits es apto para RTX 3060/4060, Apple Silicon y equipos con 8 GB de VRAM o memoria unificada.
- Opciones de despliegue: Transformers (safetensors BF16), llama.cpp (GGUF F16/Q8_0), ONNX Runtime (Q8F16), MLX y mlx-vlm (BF16/8 bits), además de endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b | 2,04B | No disponible | Texto, imagen, vídeo, audio | lfm1.0 | Hugging Face (safetensors, GGUF, ONNX, MLX) |
| LiquidAI/LFM3-VL-2B | 1,92B aprox. (lenguaje + visión) | No disponible | Texto, imagen, vídeo | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-Omni-2B | No disponible | No disponible | Texto, audio (entrada y salida) | lfm1.0 | Hugging Face |

Clairvoyance-2b se posiciona como una alternativa que unifica las entradas de LFM3-VL-2B y LFM3-Omni-2B en un único checkpoint, preservando el comportamiento de texto y visión del primero y acercándose al rendimiento de ASR del segundo (15,62% frente a 15,34% de WER en inglés acentuado). Frente a LFM3-Omni-2B, pierde la salida de voz (TTS) pero gana la comprensión de imagen y vídeo bit a bit idéntica al modelo VL.

## Limitaciones y advertencias

- El entrenamiento de audio se realizó únicamente sobre VoxPopuli en inglés; el rendimiento en otros idiomas para ASR no está validado, aunque el modelo declara soporte multilingüe de texto.
- El WER en transcripción de entidades fuera de distribución (21,97%) es notablemente superior al de LFM3-Omni-2B (7,22%), lo que indica menor robustez en dominios especializados.
- El modelo no genera audio: se omitió el decodificador de salida de voz de LFM3-Omni-2B, por lo que no sirve para TTS.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en el razonamiento sobre audio transcrito con ruido o acentos no vistos.
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los LoRAs adicionales se irán añadiendo con el tiempo; su disponibilidad y calidad pueden variar entre versiones.
- No se han publicado datos de longitud de contexto ni de latencia/throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo de origen del encoder de audio: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/voxpopuli
- LoRA typed-decisions: https://huggingface.co/sumergoconicio/Clairvoyance-2b/loras/typed-decisions/README.md
- LoRA ocr-bbox: https://huggingface.co/sumergoconicio/Clairvoyance-2b/loras/ocr-bbox/README.md
- LoRA english-transcription: https://huggingface.co/sumergoconicio/Clairvoyance-2b/loras/english-transcription/README.md
- Paper de referencia (arXiv): 2612.00514
