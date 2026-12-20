# Synapsr/komz-max-v1.1

## Resumen

Komz Max v1.1 (nombre interno `komz_max_v3`) es un modelo de reconocimiento automático del habla (ASR) de 809 millones de parámetros especializado en bretón (brezhoneg, incluyendo las variantes Kerneveg, Leoneg, Tregerieg y Gwenedeg/Vannetais) y francés. Lo desarrollan Synapsr y Lumy en Brest (komz.bzh) y se distribuye en Hugging Face bajo licencia MIT. Está afinado a partir de `openai/whisper-large-v3-turbo` y se publica en formato CTranslate2, listo para usarse con `faster-whisper`.

El modelo se obtiene por destilación de un comité de tres profesores de arquitecturas distintas (Whisper-Large-v3 de 1,55B y 32 capas, Whisper-Large-v3-Turbo de 809M y Qwen3-ASR de 2B), filtrando por consenso entre arquitecturas, y se complementa con datos de bretón verificados por humanos y un entrenamiento calibrado de detección de voz en dos formatos (NoSpeech) para reducir las alucinaciones en segmentos sin habla. Es relevante porque cubre una lengua de bajos recursos como el bretón con un WER del 10,93 % en Common Voice 22 y del 12,55 % en radio verificada por expertos, manteniendo un tamaño (809M) que cabe en GPU de consumo.

El repositorio pesa 2,4 GB e incluye pesos FP16 en la raíz (~1,62 GB) y pesos INT8/`int8_float16` en la subcarpeta `int8/` (~810 MB), con una pérdida de precisión prácticamente nula en las pruebas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) afinado desde `openai/whisper-large-v3-turbo`; destilado de un comité de tres profesores |
| Parametros totales | 809 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la información) |
| Tipos de cuantizacion | FP16 (raíz, ~1,62 GB) e INT8 / `int8_float16` (subcarpeta `int8/`, ~810 MB) |
| Idiomas soportados | bretón (`br`, variantes KLT y Gwenedeg/Vannetais) y francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con `faster-whisper`) |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

Komz Max v1.1 es un modelo Whisper de tipo encoder-decoder transformer con 809M de parámetros, derivado de `openai/whisper-large-v3-turbo` mediante destilación. El proceso de entrenamiento emplea un comité de tres profesores de arquitecturas diferentes —Whisper-Large-v3 (1,55B, 32 capas), Whisper-Large-v3-Turbo (809M) y Qwen3-ASR (2B)— cuyas predicciones se filtran por consenso entre arquitecturas para generar datos de entrenamiento de alta fiabilidad.

Además de la destilación, el modelo incorpora datos de bretón verificados al 100 % por humanos (Gold) y un entrenamiento calibrado de detección de voz en dos formatos (Calibrated Dual-Format NoSpeech) orientado a reducir las alucinaciones en segmentos sin habla sin penalizar el reconocimiento de voz real. No se detalla en la información disponible el número exacto de tokens de audio empleados ni la composición completa del dataset de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en bretón (KLT: Kerneveg, Leoneg, Tregerieg) y en la variante Gwenedeg/Vannetais, con soporte de indicación mediante `initial_prompt="Gwenedeg"`.
- Reconocimiento automático del habla en francés (`language="fr"`).
- Transcripción con marcas temporales por segmento (inicio y fin en segundos).
- Detección de voz y manejo de segmentos sin habla (música, jingles, silencio) mediante el entrenamiento NoSpeech, con rendimiento declarado en el conjunto HardNegs RAW sin VAD.
- Compatibilidad directa con `faster-whisper` y CTranslate2, incluyendo decodificación greedy y con haz (`beam_size`).
- Inferencia en FP16 e INT8 (`int8_float16`) con precisión equivalente en las pruebas declaradas.
- No dispone de capacidades de generación de texto, visión, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de radio y medios en bretón: el modelo alcanza un WER del 12,55 % en el conjunto Selaou de radio verificada por expertos (363 clips), lo que lo hace adecuado para subtitulado y archivo de emisiones en bretón.
- Subtitulado de contenido en francés y bretón: con un WER del 5,07 % en radio francesa limpia (300 clips disjuntos por episodio), puede alimentar pipelines de generación de subtítulos para medios bilingües.
- Procesamiento de corpus lingüísticos de bretón: el WER del 10,93 % en Common Voice 22 (2.865 clips) permite transcribir grabaciones de voluntarios para investigación lingüística y construcción de corpus.
- Atención al cliente o servicios públicos bilingües: integrado en un sistema de telefonía o atención ciudadana, puede transcribir llamadas en bretón y francés con detección de idioma por petición (`language="br"` o `language="fr"`).
- Reconocimiento de la variante Gwenedeg/Vannetais: con un WER del 10,30 % en el conjunto Vannetais RBG (559 clips), es adecuado para aplicaciones específicas de esta variante mediante `initial_prompt="Gwenedeg"`.
- Despliegue en GPU de consumo: los pesos INT8 (~810 MB) caben en tarjetas de gama media y permiten transcripción en tiempo real con `faster-whisper` en entornos sin infraestructura de centro de datos.
- Filtrado de audio sin habla: el entrenamiento NoSpeech y el rendimiento declarado en HardNegs RAW (8,08 % greedy sin VAD) lo hacen útil en pipelines que deben descartar música, jingles y silencios sin falsos positivos excesivos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`). WER estricto en porcentaje, menor es mejor.

| Benchmark (WER %) | Max v2 anterior | Komz Max v1.1 (FP16) | Komz Max v1.1 (INT8) |
|---|---:|---:|---:|
| Public Gold Rural Test (1.902 clips disjuntos) | 33,58 | 33,29 | 33,42 |
| Selaou Expert Verified (363 clips) | 13,04 | 12,55 | 12,55 |
| Vannetais / Gwenedeg (559 clips) | 10,45 | 10,30 | 10,46 |
| Common Voice 22 Breton (2.865 clips) | 13,24 | 11,00 | 10,93 |
| French Radio Clean (300 clips disjuntos por episodio) | 4,75 (con fuga) | 5,07 | 5,10 |
| HardNegs RAW (99 clips de música/jingle/silencio, sin VAD) | 3,03 | 8,08 (greedy) / 13,13 (beam=5) | 8,08 / 15,15 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB con pesos FP16 y aproximadamente 0,8 GB con pesos INT8 (`int8_float16`), más el consumo del runtime.
- GPU recomendadas: el autor cita velocidades de 61–99× tiempo real (FP16) y 70–105× tiempo real (INT8) en una RTX 5090; por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2–3 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas con 2 GB o más de VRAM en FP16 y con menos en INT8.
- Opciones de despliegue: `faster-whisper` con backend CTranslate2 (formato nativo del repositorio); también puede convertirse a otros formatos de Whisper si se requiere, aunque no se documenta en la información disponible.
- Latencia y throughput: 61–99× tiempo real en FP16 y 70–105× tiempo real en INT8 sobre RTX 5090, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v1.1 | 809M | no disponible | WER 10,93 % en CV22 bretón; 5,07 % en radio francesa | MIT | Hugging Face (CTranslate2) |
| openai/whisper-large-v3-turbo | 809M | no disponible | no disponible en la información | MIT | Hugging Face |
| openai/whisper-large-v3 | 1,55B | no disponible | no disponible en la información | MIT | Hugging Face |
| Qwen3-ASR | 2B | no disponible | no disponible en la información | no disponible | no disponible |

Los tres modelos de la comparativa se citan en la información como profesores del proceso de destilación, pero no se aportan sus resultados de benchmarks para bretón, por lo que no es posible una comparación numérica directa.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El WER en el conjunto Public Gold Rural Test es del 33,29 %, notablemente peor que en otros conjuntos, lo que indica dificultades en audio rural o de baja calidad.
- El rendimiento en segmentos sin habla (HardNegs RAW) empeora respecto a la versión anterior (8,08 % frente a 3,03 % en greedy), por lo que persiste riesgo de alucinación en música, jingles y silencios; se recomienda usar VAD en producción.
- El modelo solo cubre bretón y francés; no se declara soporte para otras lenguas.
- La variante Gwenedeg/Vannetais requiere indicación explícita (`initial_prompt="Gwenedeg"`); sin ella el rendimiento puede degradarse.
- El modelo es exclusivamente ASR: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero se recomienda revisar las condiciones del modelo base (`openai/whisper-large-v3-turbo`) y de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v1.1
- Sitio del proyecto: https://komz.bzh
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Versión anterior (linaje): https://huggingface.co/Synapsr/komz-max-v1
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
