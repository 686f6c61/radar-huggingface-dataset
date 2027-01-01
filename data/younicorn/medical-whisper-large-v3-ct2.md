# Younicorn/Medical-Whisper-Large-v3-CT2

## Resumen

Medical-Whisper-Large-v3-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla Na0s/Medical-Whisper-Large-v3, un Whisper Large v3 ajustado para transcripción en el ámbito médico. Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer una versión optimizada para inferencia con CTranslate2, con dos carpetas de pesos (float16 e int8_float16) y flexibilidad para escoger el tipo de cómputo en el momento de la carga.

El paquete está pensado para desarrolladores que necesitan desplegar transcripción ASR médica en GPU o CPU con menos memoria y descarga que el modelo original. La carpeta float16 ocupa 3.090 MB y la int8_float16 1.554 MB, lo que reduce el peso del repositorio (4,6 GB en total) a la mitad en la variante cuantizada.

Es relevante ahora porque convierte un ajuste específico de dominio médico en un artefacto listo para producción con CTranslate2, una librería ampliamente usada para servir modelos de voz. El modelo solo declara soporte para inglés y su licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 (transformer encoder-decoder para ASR) |
| Parámetros totales | no disponible (base Whisper Large v3, ~1.550 M según el modelo original; no confirmado en la información disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Large v3 trabaja con ventanas de 30 s de audio) |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (este último para CPU Intel) |
| Idiomas soportados | inglés (etiqueta `language: ["en"]`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente es Na0s/Medical-Whisper-Large-v3, un ajuste de Whisper Large v3 orientado a transcripción médica. Whisper Large v3 es un modelo transformer encoder-decoder diseñado para ASR multis Lenguaje, aunque esta conversión solo declara inglés. La conversión a CTranslate2 no modifica la arquitectura: reorganiza los pesos para ejecutarse con el runtime de CTranslate2 y permite seleccionar el tipo de cómputo en la carga.

No se proporciona información sobre el dataset de entrenamiento del ajuste médico, el número de tokens de audio ni si hubo técnicas de alineamiento o RLHF. La model card solo detalla los artefactos de conversión, sus precisiones y mediciones de rendimiento con CTranslate2 y CUDA sobre una NVIDIA RTX 4070 Ti (12 GB). El modelo base es Na0s/Medical-Whisper-Large-v3.

## Capacidades

- Transcripción automática de voz (ASR) en inglés.
- Reconocimiento con precisión medida en Fleurs: WER 6,61 % en fleurs-en y 6,93 % en la variante int8_float16.
- Rendimiento en audio largo: WER 9,86 % en long-fr con float16 y 10,62 % con int8_float16.
- Inferencia en GPU y CPU, con selección de tipo de cómputo en la carga (float16, bfloat16, int8, etc.).
- Compatibilidad con CTranslate2 y su ecosistema (por ejemplo, faster-whisper, que usa CTranslate2 como backend).
- Etiquetas think: no aplica a este modelo.
- Vision, tool calling, agentes y razonamiento multi-paso: no disponibles (modelo ASR).

## Casos de uso

- Transcripción de consultas médicas: el modelo transcribe audio en inglés con un WER medido de 6,61 % en Fleurs, adecuado para generar notas de consulta revisables por el personal.
- Dictado clínico en tiempo real: con 18,6x de velocidad en tiempo real en GPU (RTX 4070 Ti), puede procesar audio en directo con latencia baja.
- Indexación de grabaciones médicas: para convertir horas de audio en texto y alimentar búsqueda o sistemas de historiales electrónicos.
- Despliegue en CPU: la variante int8_float16 pesa 1.554 MB y puede cargarse con tipos int8, útil en entornos sin GPU o con memoria limitada.
- Pipelines de ASR con faster-whisper: al estar en formato CTranslate2, se integra directamente en implementaciones basadas en faster-whisper.
- Evaluación y benchmarking de ASR médico: como referencia cuantizada para comparar precisión frente a la versión float16 (diferencia de ~0,3 puntos de WER en fleurs-en).
- Sistemas de subtitulado o accesibilidad en contextos clínicos en inglés.

## Benchmarks y rendimiento

Datos de la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB, con CTranslate2 y CUDA):

| Carpeta | Tamaño | Fleurs-en WER | Fleurs-fr WER | Long-fr WER | Velocidad (GPU) | Memoria ligera |
|---|---|---|---|---|---|---|
| `float16/` | 3.090 MB | 6,61 % | 5,42 % | 9,86 % | 18,6x tiempo real | 4.285 MB |
| `int8_float16/` | 1.554 MB | 6,93 % | 5,38 % | 10,62 % | 14,1x tiempo real | 2.429 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4.285 MB para `float16/` y 2.429 MB para `int8_float16/` en carga ligera (con lotes más grandes, aumenta).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la usada para las mediciones; el consumo de memoria es bajo, por lo que cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB).
- Cabe en GPU consumer: sí, ambas carpetas caben en GPUs de 8 GB o más.
- Despliegue: CTranslate2 con CUDA o CPU; compatible con backends que usan CTranslate2 como faster-whisper. Para la carpeta `int8_float16/` se pueden cargar tipos int8.
- Latencia y throughput: 18,6x tiempo real en GPU con `float16/` y 14,1x tiempo real con `int8_float16/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-CT2 | no disponible (~1.550 M base) | no disponible | WER 6,61 % fleurs-en (float16) | Apache 2.0 | Hugging Face, formato CTranslate2 |
| Na0s/Medical-Whisper-Large-v3 | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Whisper Large v3 original | ~1.550 M | no disponible | no disponible en la información proporcionada | MIT (según Open AI, no verificado en la información disponible) | Hugging Face, formatos originales |

No hay datos de comparación con otros modelos ASR cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Solo idioma inglés declarado (`language: ["en"]`); aunque las mediciones incluyen fleurs-fr y long-fr, el uso multilingüe no está garantizado.
- Es un modelo de transcripción, no un asistente médico: puede alucinar texto en silencios o audio ruidoso, especialmente con WER superior (9,86–10,62 % en audio largo).
- La cuantización int8_float16 introduce pérdida de precisión de ~0,3 puntos de WER en fleurs-en y ~0,76 en long-fr respecto a float16.
- No se dispone de información sobre sesgos del ajuste médico ni sobre datos de entrenamiento clínico; debe validarse en el dominio de uso.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia de Open AI para Whisper (MIT, no confirmada en la información disponible).
- El uso en producción médica requiere revisión humana y cumplimiento normativo; no está avalado por certificaciones clínicas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-CT2
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3
