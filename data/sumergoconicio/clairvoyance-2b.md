# sumergoconicio/Clairvoyance-2b

## Resumen

Clairvoyance-2b es un modelo multimodal de 2,04B parametros desarrollado por el usuario sumergoconicio sobre la base de LiquidAI/LFM3-VL-2B. Su propuesta es unificar en un unico checkpoint compacto la entrada de texto, imagen, video y audio (16 kHz) con salida exclusivamente de texto, incorporando razonamiento opcional mediante etiquetas think. Tecnicamente es un empalme controlado: mantiene congelados y bit-identicos el backbone de lenguaje, la torre de vision y el proyector visual de LFM3-VL-2B, y le injerta el encoder de audio Conformer de 17 capas procedente de LiquidAI/LFM3-Omni-2B, omitiendo su decodificador de voz.

El unico componente entrenado son los 6 tensores del proyector de audio (5,77M de parametros, el 0,28% del total), ajustados durante 2 epocas sobre pares de transcripcion de facebook/voxpopuli. El proyecto se orienta a despliegue en edge y a un modelo "todo en uno" al que se le pueden acoplar LoRAs desmontables (decisiones tipadas, OCR con bounding boxes, limpieza de transcripciones en ingles) sin alterar el comportamiento base.

Es relevante porque demuestra que es posible anadir capacidad de audio a un modelo vision-lenguaje existente sin degradar sus capacidades previas: segun el autor, las salidas de texto e imagen presentan una divergencia de logits de 0,0 frente al modelo base. El modelo se publica con pesos BF16 en safetensors, GGUF F16/Q8_0, ONNX y MLX, y soporta 16 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + torre de vision + encoder de audio Conformer de 17 capas) con proyector MLP de audio |
| Parametros totales | 2,04B (1.728,80M lenguaje + 189,10M vision y proyector + 115,34M encoder de audio + 5,77M proyector de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), F16 y Q8_0 (GGUF), Q8F16 (ONNX), BF16 y 8-bit (MLX) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (BF16), GGUF, ONNX, MLX |

## Arquitectura y entrenamiento

Clairvoyance-2b parte de LiquidAI/LFM3-VL-2B y conserva el 100% de sus pesos de lenguaje y vision congelados y bit-identicos. El unico componente nuevo es el encoder de audio: un Conformer de 17 capas tomado de LiquidAI/LFM3-Omni-2B (115,34M de parametros), sin su pila de salida de voz (TTS). Entre el encoder y el backbone se inserta un proyector MLP de audio de 5,77M de parametros (6 tensores), que es el unico elemento entrenado.

El entrenamiento del proyector se realizo durante 2 epocas con maestro en FP32 sobre pares de transcripcion de facebook/voxpopuli. No se menciona RLHF, DPO ni ajuste por preferencias. El autor reporta que, pese a entrenar solo con pares de transcripcion, el backbone congelado es capaz de razonar sobre preguntas habladas dentro de los bloques de etiquetas think. No se especifican el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de VoxPopuli.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento opcional (etiquetas think).
- Comprension de imagenes y video, heredada sin cambios de LFM3-VL-2B.
- Reconocimiento automatico de voz (ASR) sobre audio de 16 kHz mediante el encoder Conformer injertado.
- Entrada any-to-any (texto, imagen, video, audio) con salida exclusivamente de texto.
- OCR con bounding boxes normalizados 0..1000, tablas y HTML mediante el LoRA `ocr-bbox`.
- Decisiones multimodales calibradas (eleccion, noul, score, triaje de mensajes, estimacion de dificultad y confianza) mediante el LoRA `typed-decisions`.
- Limpieza de transcripciones en ingles (disfluencias, puntuacion, mayusculas, formato de dictado) mediante el LoRA `english-transcription`.
- Capacidades multilingues en 16 idiomas segun los metadatos de la model card.
- Compatible con llama.cpp, ONNX Runtime y MLX, ademas de Transformers con codigo personalizado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo think esta documentado; no se detallan capacidades de agente.

## Casos de uso

- Transcripcion de voz en edge: el encoder Conformer de 115M de parametros y el backbone de 2B permiten ejecutar ASR en dispositivos con recursos limitados usando las variantes GGUF Q8_0 o MLX, con un WER de 12,61% en VoxPopuli `en/test`.
- Atencion al cliente multimodal: un unico modelo puede recibir texto, imagenes adjuntas y notas de voz del usuario, transcribir el audio y responder en texto, reduciendo el numero de servicios desplegados.
- Digitalizacion de documentos con OCR estructurado: el LoRA `ocr-bbox` devuelve Markdown con bounding boxes normalizados, tablas y HTML, util para pipelines de extraccion de datos de facturas, formularios y escaneos.
- Triaje y clasificacion de mensajes: el LoRA `typed-decisions` permite obtener decisiones calibradas (eleccion, score, confianza) sobre contenido multimodal, adecuado para enrutado de tickets o moderacion asistida.
- Dictado y notas de reunion: el LoRA `english-transcription` limpia disfluencias y aplica puntuacion y mayusculas, produciendo transcripciones listas para publicar a partir de audio de 16 kHz.
- Analisis de video corto combinado con audio: al aceptar video y audio en el mismo checkpoint, permite resumir clips con narracion o extraer informacion de escenas habladas sin orquestar modelos separados.
- Asistente de razonamiento multimodal en local: el modo think opcional sobre texto, imagen y audio hace viable un asistente privado desplegado con llama.cpp u ONNX Runtime en equipos sin GPU de datacenter.

## Benchmarks y rendimiento

| Capacidad / cohorte | Empalme sin alinear (Step 0) | Clairvoyance-2b (v1) | Referencia |
|---|---|---|---|
| Texto y razonamiento con etiquetas think | Preservado | Diferencia de logits 0,0 (bit-exact) | LiquidAI/LFM3-VL-2B |
| Comprension de imagen y video | Preservado | Diferencia de logits 0,0 (bit-exact) | LiquidAI/LFM3-VL-2B |
| VoxPopuli `en_accented/test` (100 hablantes L2 no vistos, Q8_0) | 119,55% WER | 15,62% WER | 15,34% WER (LFM3-Omni-2B-Q8_0, sin think) |
| VoxPopuli `en/test` (100 clips, Q8_0) | 153,13% WER | 12,61% WER | 6,82% WER (LFM3-Omni-2B-Q8_0, sin think) |
| Transcripcion de entidades fuera de distribucion (100 clips, Q8_0) | 55,12% WER | 21,97% WER | 7,22% WER (LFM3-Omni-2B-Q8_0, sin think) |
| Suite combinada de 300 clips de voz (llama.cpp Q8_0) | 111,47% WER | 16,52% WER (285/300 victorias) | 10,26% WER (LFM3-Omni-2B-Q8_0, sin think) |
| NLL en `test` retenido (2.141 clips, 58.896 tokens) | 1,8105 (66,58% acc) | 0,4921 (88,37% acc) | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 20,2 GB porque incluye todas las variantes (safetensors BF16, GGUF F16/Q8_0, ONNX Q8F16 y MLX BF16/8-bit); el modelo tiene 2,04B parametros, por lo que las variantes cuantizadas Q8_0 o 8-bit son las indicadas para equipos modestos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la model card; el proyecto esta etiquetado como "edge" y ofrece formatos GGUF, ONNX Runtime y MLX orientados a ese escenario.
- Opciones de despliegue: Transformers (con codigo personalizado), llama.cpp (GGUF), ONNX Runtime (ONNX) y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b | 2,04B | no disponible | Texto, imagen, video, audio | lfm1.0 | Hugging Face (safetensors, GGUF, ONNX, MLX) |
| LiquidAI/LFM3-VL-2B | ~1,92B (lenguaje + vision) | no disponible | Texto, imagen, video | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | Audio y voz (con decodificador TTS) | lfm1.0 | Hugging Face |

Frente a LFM3-VL-2B, Clairvoyance-2b anade entrada de audio con un incremento de 121,11M de parametros (encoder y proyector) manteniendo el comportamiento de texto e imagen sin cambios. Frente a LFM3-Omni-2B, ofrece un WER algo superior en ingles estandar (12,61% frente a 6,82%) pero conserva la torre de vision y el backbone VL, y no incluye salida de voz.

## Limitaciones y advertencias

- El WER en dominios fuera de distribucion (transcripcion de entidades, 21,97%) y en ingles estandar (12,61%) es notablemente peor que el de LFM3-Omni-2B (7,22% y 6,82% respectivamente).
- El proyector de audio se entreno solo con pares de transcripcion de VoxPopuli, por lo que el rendimiento en otros dominios acusticos o idiomas distintos del ingles no esta validado.
- La licencia lfm1.0 (etiquetada como "other") impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo requiere codigo personalizado en Transformers (`custom_code`), lo que puede complicar la integracion en pipelines estandar.
- Riesgo de alucinacion en tareas de razonamiento multimodal: no se han publicado evaluaciones de fidelidad fuera de los benchmarks de ASR.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los LoRAs adicionales se publican por separado y su calidad depende de cada adaptador; el comportamiento base solo se garantiza con los adaptadores desmontados.
- El tamano del repositorio (20,2 GB) obliga a descargar selectivamente la variante de pesos necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fuente del encoder de audio: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/voxpopuli
- Paper referenciado (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
