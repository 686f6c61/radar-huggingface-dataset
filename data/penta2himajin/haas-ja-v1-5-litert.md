# penta2himajin/Haas-ja-v1.5-LiteRT

## Resumen

Haas-ja-v1.5-LiteRT es una conversión no oficial a LiteRT (`.tflite`) del modelo de reconocimiento automático del habla en japonés `third-intelligence/Haas-ja-v1.5`, publicada por el usuario `penta2himajin`. El modelo original está orientado a transcripción de audio en japonés y esta versión empaqueta todo el pipeline (front end log-mel, encoder FastConformer, decodificador TDT y red de hablante para modo focus) en grafos TFLite con formas fijas, pensados para delegados de GPU y NPU de LiteRT.

La conversión se realizó con `litert-torch 0.11.1` y ofrece dos variantes del encoder: `int8` (794 MB) y `fp16` (1,35 GB), además de los grafos de mel, decoder y speaker en float32. El autor reporta que en FLEURS japonés (650 enunciados, CPU de Mac) el encoder `fp16` produce la misma transcripción que la referencia PyTorch float32 en los 650 enunciados, y el `int8` obtiene un CER estricto del 3,3764 % frente al 3,3060 % de la referencia.

Es relevante porque demuestra cómo llevar un ASR japonés de tipo FastConformer + TDT con conditioning de hablante a un formato desplegable en dispositivos de borde, manteniendo streaming, transcripción offline de audio largo y los dos estilos de salida (`verbatim` e `intended`), aunque sin la vocabulario personalizado del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 24 capas) + decodificador TDT con Kimi Delta Attention (KDA) + red de hablante ReDimNet2-B6 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas fijas: 5,12 s / 10,08 s / 20 s / 30,08 s (offline) y streaming con ventana de 688 frames mel (86 frames de encoder) |
| Tipos de cuantizacion | int8 (pesos y activaciones en capas fully connected, escalas por canal de salida), fp16 (encoder) y float32 (mel, decoder, speaker) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), con `config.json` y `tokenizer.model` (SentencePiece) |

## Arquitectura y entrenamiento

El pipeline es: audio 16 kHz mono → front end log-mel (pre-énfasis 0,97, STFT de 512 puntos con ventana de 400 muestras y hop 160, 128 bins mel, normalización por bin sobre frames válidos) → encoder FastConformer de 24 capas → decodificación greedy TDT → texto. El encoder incluye FiLM de hablante en la entrada del primer bloque, activado con `speaker_weight = 1` y un voiceprint de 192 dimensiones para el modo focus. El decodificador TDT (`step` y `joint`) incorpora dos capas de Kimi Delta Attention en la red de predicción.

Cada grafo usa formas fijas para compatibilidad con delegados de LiteRT: el encoder expone cinco firmas (`enc_512`, `enc_1008`, `enc_2000`, `enc_3008` y `stream`) con una sola copia de los pesos. El streaming aplica máscaras de atención (`attn_blocked` [1, 86, 86]) y de convolución depthwise (`conv_right_mask` [1, 4, 86]), con 70 frames de contexto izquierdo, chunks de hasta 2 frames y look-ahead de hasta 13. El audio largo (>30 s) se corta en el punto más silencioso de 0,1 s dentro de los 2 s previos a cada marca de 30 s.

No se dispone de datos sobre el entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La conversión se realizó con `litert-torch 0.11.1`; en el encoder fp16, cada input de LayerNorm se escala por 1/16 y su epsilon por 1/256 para mantener las sumas de cuadrados en rango.

## Capacidades

- Transcripción automática de habla en japonés (ASR) en modo offline.
- Transcripción de audio largo (>30 s) mediante segmentación en puntos de silencio.
- Transcripción en streaming con contexto izquierdo y look-ahead configurables.
- Dos estilos de salida: `verbatim` (literal) e `intended` (intención), seleccionables con el parámetro `mode`.
- Modo focus: conditioning por hablante mediante voiceprint de 192 dimensiones (red ReDimNet2-B6), con longitudes de enrollment fijas de 0,5 s a 60 s.
- Tokenización SentencePiece con byte fallback.
- No incluye vocabulario personalizado del modelo original.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción en dispositivos de borde: el formato LiteRT con formas fijas y variantes int8/fp16 permite ejecutar ASR japonés en móviles o dispositivos embebidos con delegados de GPU/NPU, sin depender de un servidor.
- Subtitulado o dictado en tiempo real: el grafo `stream` con ventana de 86 frames de encoder y look-ahead de hasta 13 frames permite transcripción incremental con latencia acotada.
- Transcripción de reuniones o entrevistas largas: el modo offline con segmentación automática en puntos de silencio cada 30 s gestiona audio de duración arbitraria.
- Diarización ligera por hablante: el modo focus con voiceprint permite seguir a un hablante concreto en grabaciones con múltiples voces, útil en actas de reuniones o entrevistas.
- Generación de actas o resúmenes posteriores: la salida `intended` produce texto más limpio (sin muletillas) adecuado como entrada a un pipeline de resumen o análisis.
- Integración en apps de accesibilidad: dictado por voz en japonés en aplicaciones móviles con inferencia local, sin enviar audio a la nube.
- Evaluación comparativa de cuantización: los grafos int8 y fp16 permiten medir el impacto de la cuantización (CER 3,3764 % vs 3,3060 % en FLEURS) en un pipeline real.

## Benchmarks y rendimiento

Resultados reportados por el autor en FLEURS japonés (650 enunciados, CPU de Mac, runner `haas_ja_litert.py`):

| Modelo / variante | CER estricto | Notas |
|---|---|---|
| Referencia PyTorch float32 | 3,3060 % | Referencia del modelo original |
| Encoder `fp16` | Igual que referencia | Misma transcripción en los 650 enunciados |
| Encoder `int8` | 3,3764 % | Diferencia de +0,0704 puntos porcentuales |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Todos los resultados se midieron en CPU de Mac; los archivos no se probaron en teléfono, GPU ni NPU.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder int8 ocupa 794 MB y el fp16 1,35 GB; el resto de grafos suma unos 124 MB (mel 10,5 MB, decoder 25 MB, speaker 88,7 MB). El repo completo pesa 2,3 GB.
- GPU recomendadas: no hay datos específicos; el formato LiteRT está pensado para delegados de GPU y NPU en dispositivos móviles y embebidos.
- Compatibilidad con GPU de consumo: no disponible; no se han probado en GPU ni NPU según el autor.
- Opciones de despliegue: LiteRT (`ai-edge-litert`) con el runner Python `haas_ja_litert.py` (NumPy, ai-edge-litert, sentencepiece); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que las mediciones se hicieron en CPU de Mac.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-LiteRT | ASR FastConformer + TDT (TFLite) | japonés | Ventanas fijas de 5,12 a 30,08 s; streaming | Apache 2.0 | Hugging Face (conversión no oficial) |
| third-intelligence/Haas-ja-v1.5 | ASR FastConformer + TDT (original) | japonés | Offline, long-form y streaming; incluye vocabulario personalizado | no disponible | Hugging Face |
| Otros ASR japoneses (p. ej. Whisper, ReazonSpeech) | ASR transformer | multilingüe / japonés | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de comparación documentado es el modelo base `third-intelligence/Haas-ja-v1.5`.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni revisada por Third Intelligence.
- Solo japonés; no hay soporte multilingüe.
- No incluye el vocabulario personalizado del modelo original.
- El modo focus redondea la duración del enrollment a la longitud fija más cercana de la lista (0,5 s a 60 s), por lo que enrollments de longitud intermedia usan un fragmento ligeramente más corto.
- Las formas fijas obligan a rellenar (padding) cada clip a la ventana más pequeña que lo contenga; el padding se enmascara, pero implica cómputo extra.
- Los resultados se midieron solo en CPU de Mac; no hay validación en GPU, NPU ni teléfono.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia y condiciones del modelo base.

## Enlaces

- [penta2himajin/Haas-ja-v1.5-LiteRT en Hugging Face](https://huggingface.co/penta2himajin/Haas-ja-v1.5-LiteRT)
- [third-intelligence/Haas-ja-v1.5 (modelo base)](https://huggingface.co/third-intelligence/Haas-ja-v1.5)
