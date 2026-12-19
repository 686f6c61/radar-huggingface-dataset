# sumergoconicio/Clairvoyance-2b

## Resumen

Clairvoyance-2b es un modelo multimodal de 2.04B parametros desarrollado por el usuario sumergoconicio sobre el checkpoint LiquidAI/LFM3-VL-2B. Su propuesta es unificar en un unico modelo compacto la entrada de texto, imagen, video y audio (16 kHz), con salida exclusivamente de texto y modo de razonamiento opcional. La innovacion principal es la injertacion del encoder de audio Conformer de 17 capas proveniente de LiquidAI/LFM3-Omni-2B, manteniendo congelados y bit-identicos el backbone de lenguaje y la torre de vision del modelo base.

El entrenamiento se limita a los 6 tensores del proyector de audio (5.772.800 parametros, un 0.28% del total) sobre el dataset facebook/voxpopuli, en dos epocas con maestro FP32. El resultado es un modelo "omnimodal in, text out" que conserva exactamente el comportamiento de LFM3-VL-2B en texto, razonamiento y vision, y anade transcripcion de voz con una calidad cercana a la del modelo nativo de audio.

Es relevante ahora por su enfoque de despliegue en el borde (edge): un unico checkpoint de 2B con variantes GGUF, ONNX Runtime y MLX, pensado para ejecutarse en hardware modesto y para actuar como proveedor unico de inferencia (chat, razonamiento, OCR, ASR) mediante LoRAs desmontables sin deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + torre de vision + encoder de audio Conformer de 17 capas), etiqueta `lfm3_vl` |
| Parametros totales | 2.04B (1.728,80M lenguaje + 189,10M vision y proyector + 115,34M audio + 5,77M proyector de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), F16 y Q8_0 (GGUF), Q8F16 (ONNX), BF16 y 8-bit (MLX) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (`license: other`) |
| Formato de pesos | safetensors, GGUF, ONNX, MLX |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B (commit `2c4698d3`) y conserva sin modificar el backbone de lenguaje (`model.language_model`, 1.728,80M parametros) y la torre de vision con su proyector (`vision_tower`, `multi_modal_projector`, 189,10M parametros). A ese esqueleto se le acopla el encoder de audio Conformer de 17 capas de LiquidAI/LFM3-Omni-2B (commit `c01718a5`, 115,34M parametros), congelado, omitiendo el decodificador de salida de voz (TTS) del modelo original.

Lo unico entrenado es el proyector MLP de audio (`model.audio_projector` / `mm.a.mlp`), compuesto por 6 tensores y 5.772.800 parametros, ajustado sobre pares de transcripcion de facebook/voxpopuli (commit `42f01879`) durante 2 epocas con maestro en FP32. No se menciona RLHF, DPO ni ajuste por instrucciones en la informacion disponible. La verificacion reportada indica divergencia de logits de 0.0 en texto y vision frente a LFM3-VL-2B en BF16 y en llama.cpp Q8_0, es decir, comportamiento bit-exacto en esas modalidades.

Sobre el modelo se publican LoRAs desmontables y "zero-drift" en cuatro formatos (PyTorch PEFT, GGUF, ONNX Runtime y MLX): `typed-decisions` (decisiones multimodales calibradas con `choice`, `noul`, `score`, triaje de mensajes y estimacion de dificultad/confianza, versiones v1, v2 y v3), `ocr-bbox` (OCR Markdown con cajas delimitadoras normalizadas 0..1000, tablas, HTML y texto plano) y `english-transcription` (limpieza de transcripciones ASR en ingles: disfluencias, puntuacion, mayusculas y formato de dictado).

## Capacidades

- Generacion de texto y razonamiento paso a paso con modo de pensamiento opcional (etiquetas think).
- Comprension de imagen y video (heredada bit-exacta de LFM3-VL-2B).
- Entrada de audio a 16 kHz y transcripcion automatica de voz (ASR), incluida la capacidad de razonar sobre preguntas habladas dentro de los bloques de pensamiento pese a haber sido entrenado solo con pares de transcripcion.
- OCR con localizacion mediante el LoRA `ocr-bbox`.
- Decisiones multimodales calibradas y triaje mediante el LoRA `typed-decisions`.
- Limpieza y formateo de transcripciones en ingles mediante el LoRA `english-transcription`.
- Conversacion multiturno (etiqueta `conversational`).
- Soporte multilingue en 17 idiomas a nivel de backbone; el ASR entrenado se limita a ingles (VoxPopuli).
- Compatibilidad con `llama.cpp`, ONNX Runtime y MLX para despliegue en el borde.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Transcripcion de voz en el borde: el modelo acepta audio de 16 kHz y transcribe en local con cuantizacion Q8_0, sin depender de servicios en la nube, gracias al encoder Conformer injertado y a los formatos GGUF y ONNX.
- Asistente multimodal unico en dispositivo: un solo checkpoint de 2B atiende chat de texto, preguntas sobre imagenes y transcripcion de audio, lo que simplifica el despliegue en aplicaciones de escritorio o moviles.
- OCR estructurado de documentos: con el LoRA `ocr-bbox` se obtiene Markdown con cajas delimitadoras normalizadas, tablas y HTML, util para digitalizacion de facturas, formularios y capturas.
- Triaje y enrutado de mensajes: el LoRA `typed-decisions` permite clasificar mensajes con salida calibrada (`choice`, `score`, estimacion de confianza), adecuado para bandejas de entrada o moderacion.
- Dictado y limpieza de notas: el LoRA `english-transcription` elimina disfluencias y aplica puntuacion y mayusculas sobre la salida ASR, pensado para herramientas de toma de notas.
- Analisis de video corto con narracion: al combinar entrada de video y audio, el modelo puede resumir clips donde hay que entender tanto lo visual como lo hablado, con salida de texto.
- Razonamiento sobre preguntas habladas: el backbone congelado resuelve preguntas formuladas en audio dentro de bloques de pensamiento, util para asistentes por voz que requieren razonamiento multi-paso.

## Benchmarks y rendimiento

| Capacidad / Cohorte | Splice sin alinear (Step 0) | Clairvoyance-2b (v1) | Referencia |
|---|---|---|---|
| Texto y razonamiento (etiquetas think) | Preservado | Bit-exacto (0.0 de diferencia de logits) | LiquidAI/LFM3-VL-2B |
| Comprension de imagen y video | Preservado | Bit-exacto (0.0 de diferencia de logits) | LiquidAI/LFM3-VL-2B |
| VoxPopuli `en_accented/test` (100 hablantes L2 no vistos, Q8_0) | 119,55% WER | 15,62% WER | 15,34% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| VoxPopuli `en/test` (100 clips, Q8_0) | 153,13% WER | 12,61% WER | 6,82% WER (LFM3-Omni-2B-Q8_0) |
| Transcripcion de entidades fuera de distribucion (100 clips, Q8_0) | 55,12% WER | 21,97% WER | 7,22% WER (LFM3-Omni-2B-Q8_0) |
| Suite combinada de 300 clips de voz (llama.cpp Q8_0) | 111,47% WER | 16,52% WER (285/300 victorias) | 10,26% WER (LFM3-Omni-2B-Q8_0) |
| NLL en `test` retenido (2.141 clips, 58.896 tokens) | 1,8105 (66,58% acc) | 0,4921 (88,37% acc) | no disponible |

No se han publicado resultados de benchmarks estandar de texto (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos disponibles se centran en ASR y en la verificacion de equivalencia bit-exacta con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el repositorio ocupa 20,2 GB en total, pero incluye multiples formatos (safetensors, GGUF, ONNX, MLX).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el proyecto esta orientado a edge y ofrece Q8_0 y 8-bit, pero no se documentan cifras concretas de memoria.
- Opciones de despliegue: Transformers (safetensors BF16), llama.cpp (GGUF F16/Q8_0), ONNX Runtime (Q8F16) y MLX (BF16/8-bit).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b | 2.04B | no disponible | texto, imagen, video, audio | lfm1.0 | Hugging Face (safetensors, GGUF, ONNX, MLX) |
| LiquidAI/LFM3-VL-2B | ~1.92B (lenguaje + vision) | no disponible | texto, imagen, video | no disponible en la informacion | Hugging Face |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | texto, imagen, video, audio (con salida de voz) | no disponible en la informacion | Hugging Face |

Frente a LFM3-VL-2B, Clairvoyance-2b anade entrada de audio con equivalencia bit-exacta en texto y vision. Frente a LFM3-Omni-2B, prescinde del decodificador de voz pero conserva el encoder de audio, con un WER algo superior en la suite combinada (16,52% frente a 10,26%) y practicamente identico en ingles con acento (15,62% frente a 15,34%).

## Limitaciones y advertencias

- El ASR se entreno unicamente con VoxPopuli en ingles; no hay evidencia de calidad de transcripcion en los otros 16 idiomas del backbone.
- El WER en transcripcion de entidades fuera de distribucion es notablemente peor que el de LFM3-Omni-2B (21,97% frente a 7,22%).
- El modelo base es un fine-tune de terceros sobre LFM3-VL-2B; la licencia lfm1.0 (`license: other`) puede imponer restricciones al uso comercial que deben revisarse en el archivo LICENSE antes de produccion.
- El recuento de parametros no esta verificado y el tamano del repositorio (20,2 GB) incluye multiples formatos, por lo que no debe usarse para estimar requisitos de memoria.
- Riesgo de alucinacion inherente a modelos de 2B, no cuantificado en la informacion disponible.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con entradas largas.
- Los LoRAs son especificos de tarea y deben montarse y desmontarse correctamente; el comportamiento bit-exacto solo se garantiza con el adaptador desmontado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo fuente del encoder de audio: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/voxpopuli
- Paper referenciado (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
- LoRA `typed-decisions`: loras/typed-decisions/README.md (v3, v2, v1)
- LoRA `ocr-bbox`: loras/ocr-bbox/README.md (v1)
- LoRA `english-transcription`: loras/english-transcription/README.md (v1)
