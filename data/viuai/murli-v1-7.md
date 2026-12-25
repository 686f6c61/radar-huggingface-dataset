# ViuAI/Murli-V1.7

## Resumen

Murli TTS V1.7 Pro es un modelo de síntesis de voz (text-to-speech) multi-locutor en hindi desarrollado por ViuAI, con 134,42 millones de parámetros y entrenado íntegramente desde cero. Genera audio a 24 kHz a partir de texto en hindi con normalización específica del idioma, incluyendo expansión de cifras, monedas, unidades y abreviaturas en devanagari. Es la evolución de Murli V1.6 (37,75 M, un solo locutor), con 3,6 veces más capacidad acústica y soporte para 396 locutores.

El modelo combina un codificador de texto con 8 capas RoPE, un mecanismo MAS exacto, predictores de duración, tono Log-F0 y energía condicionados por Speaker-FiLM, y un backbone de flow matching OT-CFM híbrido con 14 capas ConvNeXt-V2 + DiT RoPE. Se entrenó durante 80.000 pasos sobre el corpus ViuAI/Murli-Hindi-Corpus (140,18 horas, 396 locutores) en una única RTX 3090.

Su relevancia radica en ser uno de los pocos TTS multi-locutor en hindi entrenados desde cero con licencia Apache 2.0, sin dependencias de modelos propietarios, y con un pipeline de normalización textual específico para hindi indio que cubre casos frecuentes (símbolos ₹/INR, unidades, horas AM/PM, abreviaturas devanagari) que suelen romper los TTS genéricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS con flow matching OT-CFM; codificador de texto RoPE (8 capas, d=512) + MAS exacto + Speaker-FiLM + DiT híbrido ConvNeXt-V2/RoPE (14 capas, d=640) |
| Parámetros totales | 134.423.691 (acústicos entrenables); ficha declara 134,42 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS a nivel de frase; segmentado por `।`) |
| Tipos de cuantización | no disponible (pesos `best.pt` en PyTorch; sin versiones cuantizadas publicadas) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, EMA); repo de 1,1 GB; vocoder externo `charactr/vocos-mel-24khz` |

## Arquitectura y entrenamiento

Murli V1.7 emplea una arquitectura híbrida para TTS: un codificador de texto con 8 capas RoPE (dimensión 512, 8 cabezas, QK-Norm, SwiGLU de 2048), un mecanismo MAS (monotonic alignment search) exacto, y tres predictores de prosodia (duración, Log-F0 y energía) condicionados por Speaker-FiLM. El modelo acústico es un DiT de 14 capas con bloques híbridos ConvNeXt-V2 (k=7 con GRN) y RoPE, dimensión 640, 10 cabezas, QK-Norm, AdaLN-Zero y SwiGLU de 1792, entrenado con flow matching por optimal transport (OT-CFM). El vocoder utilizado en inferencia es `charactr/vocos-mel-24khz`.

El modelo se entrenó desde cero durante 80.000 pasos sobre el dataset propio ViuAI/Murli-Hindi-Corpus (140,18 horas, 396 locutores), en una única RTX 3090 con bf16, batch size 16 y scheduler de LR coseno (1,5e-4 a 7,5e-6). Se reporta mejora monótona de `best.pt` en cada checkpoint de 10.000 pasos. No se menciona entre los datos proporcionados el uso de RLHF, DPO u otras fases de alineación posteriores al entrenamiento supervisado.

El pipeline incluye un tokenizador y normalizador de hindi con G2P/IPA unificado (VOCAB=128, IDs activos 0..90), asimilación contextual de Anusvara (`varga_nasal`), eliminación de schwa, soporte de nuqta y conjunciones, y expansión automática de `%`, `₹`, `Rs.`, `INR`, `रु.`, `$`, `°C`/`°F`, `AM`/`PM` (con deduplicado de "बजे"), `km`/`kg`/`cm`/`mm`/`ml`/`gm`, abreviaturas devanagari (`डॉ.`, `प्रो.`, `पं.`, `स्व.`), números pegados (`2026में`, `10वीं`) y normalización de "हजार".

## Capacidades

- Síntesis de voz en hindi a 24 kHz con 396 locutores (`speaker 0..395`).
- Estilos prosódicos por locutor: `neutral`; algunos locutores (`0`, `7`) soportan también `story`, `happy`, `sad`.
- Control de velocidad (`--speed`), pasos de muestreo (`--steps`), CFG (`--cfg`) y temperatura (`--temperature`).
- Normalización robusta de texto hindi indio (monedas, unidades, horas, abreviaturas, números pegados).
- Segmentación por frase (`।`) con nivelado RMS entre fragmentos y pausas de respiración a nivel de cláusula.
- Relleno de 80 ms / 120 ms al inicio y al final de la locución.
- CFG "speaker-safe" para evitar degradación entre voces en modo guiado.
- No incluye tool calling, razonamiento, visión ni multimodalidad: es específicamente un modelo TTS.

## Casos de uso

- Audiolibros y narración de ficción en hindi: los locutores `0` (rasa male) y `7` (rasa female) admiten los estilos `story`, `happy` y `sad`, lo que permite marcar cambios emocionales por escena sin cambiar de voz.
- Atención al cliente en hindi: el modelo ofrece 396 voces seleccionables y la normalización de números, monedas y horas AM/PM hace innecesario pre-procesar manualmente textos con cifras o importes.
- Noticias y boletines: la segmentación automática por `।` con nivelado de loudness entre fragmentos produce audio homogéneo en piezas largas sin saltos de volumen entre frases.
- Asistentes de voz y altavoces inteligentes: la inferencia local con vocoder Vocos y un modelo de 134 M encaja en GPUs de consumo, permitiendo despliegue en el borde sin servicios externos.
- Doctores y publicidad de textos devanagari: la normalización de abreviaturas (`डॉ.`, `प्रो.`, `स्व.`) evita lecturas literalizadas incorrectas en locuciones institucionales.
- Doblaje y prosodia por locutor: los predictores de duración, Log-F0 y energía con Speaker-FiLM permiten mantener coherencia prosódica entre fragmentos generados de forma independiente con un mismo speaker ID.
- Generación de material educativo para idioma hindi: la expansión automática de unidades (`km`, `kg`, `cm`, `ml`) y de porcentajes y símbolos `₹`/`$` simplifica la lectura de contenidos matemáticos y financieros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo declara 134,42 M de parámetros acústicos; el repo ocupa 1,1 GB (incluye pesos en `best.pt` y código).
- Inferencia en bf16: huella aproximada de ~270 MB para pesos acústicos, más el vocoder `charactr/vocos-mel-24khz`; el resto del repo (código y utilidades) no se carga en VRAM.
- Entrenamiento documentado: una RTX 3090 con bf16, batch size 16 y 80.000 pasos; configurable con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` y `MURLI_PRELOAD_RAM=1`.
- Cabe en GPUs de consumo modernas (RTX 3060/4060 en adelante); en inferencia no se requiere A100/H100.
- Despliegue: paquete `murli` en Python con `python -m murli.infer`; vocoder Vocos. No se documentan integraciones oficiales con vLLM, TGI, Ollama ni llama.cpp (el formato `best.pt` es PyTorch, no GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada (ni cifras de benchmarks, ni tamaño de contexto, ni latencias de modelos alternativos). Los parámetros verificables de Murli V1.7 son: 134,42 M, hindi, 24 kHz, 396 locutores, licencia Apache 2.0 y corpus propio de 140,18 horas.

| Modelo | Parámetros | Idiomas | Locutores | Licencia | Notas |
|---|---|---|---|---|---|
| Murli V1.7 Pro | 134,42 M | hi | 396 | Apache 2.0 | Desde cero, 24 kHz, vocoder Vocos |
| Murli V1.6 | 37,75 M | hi | 1 | Apache 2.0 (según repo del autor) | Predecesor single-speaker |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No constan en la información proporcionada |

## Limitaciones y advertencias

- Solo hindi (`hi`); no se ha entrenado ni validado en otros idiomas, pese a que la normalización cubre algunos símbolos latinos (`%`, `$`, `km`).
- Es un modelo de síntesis de voz, no de razonamiento ni de generación de texto: no soporta tool calling, agentes ni contexto largo.
- Es un lanzamiento reciente (creado el 25/12/2026) con 0 descargas y 0 likes en Hugging Face: sin validación externa de la comunidad.
- No se han publicado resultados de benchmarks objetivos (MOS, WER, similitud de locutor), por lo que la calidad subjetiva no está cuantificada.
- Riesgo de alucinaciones no aplica en el sentido de texto, pero sí de artefactos acústicos ante entradas fuera de distribución (texto en inglés, símbolos no contemplados, números muy largos).
- La inferencia está ligada al vocoder `charactr/vocos-mel-24khz`, que es una dependencia adicional con su propia licencia y versión.
- Los estilos prosódicos (`story`, `happy`, `sad`) solo están documentados para los locutores `0` y `7`; usarlos con otros speaker IDs puede producir resultados no previstos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del corpus ViuAI/Murli-Hindi-Corpus, que puede tener condiciones específicas para reentrenamiento o redistribución derivada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/Murli-V1.7
- Repositorio espejo de código: https://huggingface.co/ViuAI/Murli-V1.7-Code
- Dataset de entrenamiento: https://huggingface.co/datasets/ViuAI/Murli-Hindi-Corpus
- Vocoder utilizado: https://huggingface.co/charactr/vocos-mel-24khz
