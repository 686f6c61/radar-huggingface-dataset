# ViuAI/Murli-V1.7-Code

## Resumen

Murli TTS V1.7 Pro es un modelo de síntesis de voz (text-to-speech) multi-hablante en hindi, desarrollado por ViuAI y entrenado desde cero. Con 134,42 millones de parámetros y una frecuencia de muestreo de 24 kHz, sintetiza voz a partir de texto en hindi con normalización lingüística específica del idioma (números, unidades, abreviaturas en devanagari y elementos contextuales como el anusvara). Su propósito es ofrecer un sistema TTS de código abierto con calidad de estudio y soporte real para múltiples voces dentro de un solo modelo.

El modelo se entrenó durante 80.000 pasos sobre el corpus ViuAI/Murli-Hindi-Corpus (140,18 horas de audio, 396 hablantes) y representa una actualización de Murli V1.6 (37,75 M, un solo hablante): 3,6 veces más capacidad acústica, 396 voces y condicionamiento prosódico mediante Speaker-FiLM. La arquitectura combina un encoder de texto RoPE, predicción de duraciones, tono y energía, y un backbone híbrido ConvNeXt-V2 más DiT con entrenamiento por flow matching (OT-CFM).

Es relevante porque cubre un hueco concreto: TTS en hindi multi-hablante con licencia Apache 2.0, pesos abiertos y reproducibilidad completa del entrenamiento sobre una única GPU consumer (RTX 3090), algo atípico en esta categoría. El repositorio incluye tanto los pesos como el código de inferencia y de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural: encoder de texto RoPE (8 capas, d=512, 8 cabezas, QK-Norm, SwiGLU=2048) + MAS exacto + predictores Speaker-FiLM de duracion, F0 y energia + backbone hibrido ConvNeXt-V2 (k=7, GRN) de 14 capas y RoPE DiT (d=640, 10 cabezas, AdaLN-Zero, SwiGLU=1792) con OT-CFM; vocoder externo charactr/vocos-mel-24khz |
| Parametros totales | 134,42 M (134.423.691 parametros acusticos entrenables) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS; se segmenta por frases con el signo "।") |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en bf16; el repositorio publica checkpoint `best.pt` en PyTorch) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, `latest.pt`); repositorio de 15,1 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow matching condicional sobre espectrogramas mel. El texto pasa por un encoder de 8 capas con RoPE, QK-Norm y FFN SwiGLU de 2048; un alineamiento monotónico exacto (MAS) y predictores Speaker-FiLM estiman duración, log-F0 y energía condicionados al hablante. La red acústica es un DiT de 14 capas con bloques ConvNeXt-V2 (kernel 7, GRN) y RoPE DiT con AdaLN-Zero, entrenada con optimal-transport conditional flow matching (OT-CFM). El vocoder es `charactr/vocos-mel-24khz`, externo al modelo.

El entrenamiento se realizó 100 % desde cero con 80.000 pasos, batch de 16, precisión bf16 y una LR cosenoidal de 1.5e-4 a 7.5e-6, sobre una sola RTX 3090. El corpus de entrenamiento es ViuAI/Murli-Hindi-Corpus: 140,18 horas de audio con 396 hablantes. La tokenización fusiona G2P y IPA con un vocabulario de 128 entradas (IDs activos 0–90), con eliminación de schwa, soporte de nuqta y conjunciones, asimilación contextual de anusvara y expansión automática de símbolos (%, ₹, Rs., INR, $, °C/°F, AM/PM, km, kg, cm, mm, ml, gm) y abreviaturas en devanagari (डॉ., प्रो., पं., स्व.). No se documenta RLHF ni DPO.

## Capacidades

- Síntesis de voz en hindi a 24 kHz con 396 voces (IDs 0–395).
- Control de prosodia mediante Speaker-FiLM y estilos declarados para algunas voces (neutral, story, happy, sad).
- Mezcla configurable de estilos por voz: las voces 0 y 7 admiten los cuatro estilos; las demás se limitan a neutral.
- Normalización de texto hindi antes de la síntesis: números, monedas, unidades, porcentajes, temperaturas, horas y abreviaturas.
- Control de velocidad (`--speed`), número de pasos de muestreo (`--steps`), CFG (`--cfg`), temperatura y sway.
- Segmentación por frases con `।`, nivelado de sonoridad RMS entre fragmentos y pausas de respiración a nivel de cláusula.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente texto a voz.

## Casos de uso

- Audiolibros y narración: las voces 0 (`rasa_male_01`) y 7 (`rasa_female_01`) admiten estilos story, happy y sad, y el modelo segmenta por frases con nivelado RMS, lo que facilita narraciones largas con volumen constante.
- Locuciones comerciales y anuncios: las voces 17 (41,06 h de audio) y 245 (31,38 h) tienen la mayor cobertura del corpus y son adecuadas para frases comerciales tipo cuña, con velocidad ajustable para encajar en una duración objetivo.
- Accesibilidad y lectura en voz alta: el modelo normaliza monedas, porcentajes, unidades y horas en hindi, por lo que puede convertir avisos, saldos o noticias en audio inteligible sin preprocesado manual.
- Asistentes de voz embebidos: al ser un modelo de 134 M de parámetros con licencia Apache 2.0, se puede desplegar en local (servidor o GPU consumer) para asistentes en hindi sin depender de API de terceros.
- Doblaje y doblaje de contenidos formativos: la ventana de voces del corpus y el control de estilo permiten asignar voces distintas a personajes o secciones dentro de un mismo audio.
- Contenido de podcast y resúmenes automáticos: la segmentación por frases y las pausas de respiración producen audio natural para leer boletines o resúmenes generados por texto.
- Prototipado de productos TTS en hindi: el repositorio incluye código de entrenamiento reproducible en una RTX 3090 y el script `murli.infer`, lo que sirve para ajustar el modelo a un dominio concreto (por ejemplo, voces propias) si se dispone de datos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que `best.pt` mejoró de forma monótona en cada checkpoint de 10.000 pasos (de 10k a 80k), sin métricas objetivas como MOS, WER ni comparativas numéricas frente a otros sistemas.

## Requisitos de hardware

- Inferencia: el modelo tiene 134,42 M de parámetros; la model card indica ejecución en bf16 y recomienda `--steps 48`, con lo que cabe con holgura en cualquier GPU consumer con al menos unos pocos GB de VRAM libres para pesos y vocoder.
- GPU recomendadas: la propia model card documenta el entrenamiento en una RTX 3090; para inferencia, una RTX 3060 o superior es suficiente. No se indican requisitos para A100 u H100.
- Despliegue: el flujo documentado es PyTorch con `murli.infer` (argumentos `--checkpoint`, `--mode`, `--speaker`, `--style`, `--speed`, `--steps`, `--cfg`, `--temperature`, `--sway`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, lo que es coherente con un modelo TTS y no un LLM.
- Dependencias oficiales: `vocos==0.1.0`, `soundfile`, `huggingface_hub>=0.27,<2`, `num2words==0.5.14`, `cmudict==1.0.32`, `torch`.
- Latencia y throughput: no disponibles. El número de pasos de muestreo (48 por defecto) y el vocoder determinan el coste por frase.

## Comparativa con modelos similares

No se proporcionan datos de benchmarks ni de otros modelos TTS comparables en la información disponible. A modo de contexto, el propio autor compara Murli V1.7 con Murli V1.6 (su versión anterior, 37,75 M y un solo hablante): 3,6 veces más capacidad acústica, 396 voces frente a una y condicionamiento prosódico Speaker-FiLM. No se dispone de comparaciones con otros sistemas TTS en hindi.

## Limitaciones y advertencias

- Solo soporta hindi; no hay evidencia de rendimiento en otros idiomas pese a la normalización de símbolos y unidades.
- El texto de entrada debe estar en hindi o en caracteres que el normalizador reconozca; entradas fuera de ese dominio pueden producir lecturas incorrectas.
- Solo dos voces (0 y 7) declaran soporte de estilos distintos de neutral; el resto del catálogo es neutral, lo que limita la expresividad del corpus completo.
- Riesgo de alucinación acústica y artefactos en textos muy largos o con puntuación inusual; la segmentación por `।` es la mitigación documentada, pero no hay métricas de calidad publicadas.
- El repositorio pesa 15,1 GB (incluye checkpoints `best.pt` y `latest.pt`), lo que encarece el despliegue y la descarga.
- No se documentan sesgos de género o de hablante; el corpus tiene 396 voces, pero no se detalla su composición demográfica.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin garantías. Debe verificarse el cumplimiento de las licencias de las dependencias (por ejemplo, `cmudict`, `vocos`) y del corpus de entrenamiento.
- Para producción se recomienda usar pesos EMA (el valor por defecto) y los parámetros de muestreo recomendados (`steps 48`, `cfg 1.5`, `temperature 0.75`, `sway 0.0`, `speed 0.90`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/Murli-V1.7-Code
- Repositorio de pesos y código: https://huggingface.co/ViuAI/Murli-V1.7
- Corpus de entrenamiento: https://huggingface.co/datasets/ViuAI/Murli-Hindi-Corpus
- Vocoder: `charactr/vocos-mel-24khz` (referenciado en la model card)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
