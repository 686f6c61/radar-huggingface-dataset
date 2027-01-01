# Scicom-intl/Drama3-Expressive-Tags-Whisper-Large-V3

## Resumen

Drama3-Expressive-Tags-Whisper-Large-V3 es un modelo de reconocimiento automático del habla (ASR) derivado de Whisper large-v3 y afinado por Scicom-intl a partir de Gemini-Expressive-Tags-Whisper-Large-V3. Su particularidad es que, además de transcribir las palabras, anota la interpretación actoral del clip mediante una de 59 etiquetas de prompt en formato `{etiqueta}` (por ejemplo `{breathy}`, `{very sad, on the verge of tears}`) y marca los sonidos no verbales en su posición exacta con corchetes (`[laughs]`, `[sighs]`, `[coughs]`, `[clears throat]`, `[cries]`, `[breathes]`, `[gasps]`, `[groans]`).

El modelo está pensado para auditar la expresividad de sistemas de texto a voz en malayo (ms) e inglés de Malasia (en): permite comprobar si una síntesis generada a partir de un prompt actoral cumple lo solicitado. La versión del 29 de diciembre de 2026 corrige los fallos de la primera en la detección de toses y carraspeos, pasando de 0 % a 99 % en `[clears throat]` y de 21 % a 97 % en `[coughs]` sobre clips generados no vistos en entrenamiento.

Con 1.543.490.560 parámetros, arquitectura Whisper large-v3 y un repositorio de 6,2 GB en safetensors, se publica bajo la Fish Audio Community License y soporta dos idiomas: malayo e inglés de Malasia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper large-v3 (ASR con etiquetado paralingüístico) |
| Parametros totales | 1.543.490.560 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propias de Whisper large-v3; no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Malayo (ms) e inglés de Malasia (en) |
| Licencia | Fish Audio Community License (campo `license: other`) |
| Formato de pesos | safetensors (tamaño del repositorio: 6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3 en formato Transformers y se ha afinado (relación `finetune`) desde Gemini-Expressive-Tags-Whisper-Large-V3. A diferencia del modelo base, que emite 6 emociones, 5 modos de habla y sonidos con etiquetas XML (`<angry>…</angry>`), Drama3 emite una de 59 etiquetas de prompt en llaves al inicio o dentro del texto, junto con sonidos no verbales entre corchetes insertados en el punto del audio donde ocurren. La salida mezcla, por tanto, transcripción literal y anotación paralingüística en una sola secuencia.

No se documentan en la información disponible el número de tokens de audio, la composición del dataset de entrenamiento ni el uso de RLHF o DPO. La model card describe explícitamente que el modelo se entrenó con clips generados de líneas no vistas (síntesis) y que no se entrenó con los conjuntos grabados usados en evaluación (Expresso, CREMA-D y NonverbalTTS), lo que permite medir su generalización a voz humana real. El entrenamiento de etiquetas se realizó en malayo e inglés, aunque el modelo base aprendió etiquetas en más idiomas.

## Capacidades

- Transcripción ASR en malayo e inglés de Malasia, con tasas de error de palabra del 0,2 % en habla generada y del 6,4 % en Expresso, 2,1 % en CREMA-D y 8,5 % en NonverbalTTS.
- Etiquetado de interpretación actoral mediante 59 prompts (incluido `neutral`), en formato `{etiqueta}`.
- Detección de sonidos no verbales insertados en línea: `[laughs]`, `[sighs]`, `[coughs]`, `[clears throat]`, `[cries]`, `[breathes]`, `[gasps]`, `[groans]`.
- Reconocimiento de emociones en habla: felicidad, enfado, tristeza, miedo, sorpresa, asco y susurro (`whisper`).
- Reconocimiento de voz susurrada: detecta el 100 % de los 87 susurros generados y el 94 % de los 600 clips de Expresso (frente al 1 % del modelo base).
- Reconocimiento de tristeza en voz grabada: 62 % de los 600 clips tristes de Expresso y 35 % de los 1.271 de CREMA-D.
- Soporte multilingüe limitado a los dos idiomas indicados; no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`) y con la librería `transformers`.

## Casos de uso

- Evaluación de sistemas TTS con control actoral: se sintetizan frases a partir de prompts como `{happy}` o `{very sad, on the verge of tears}` y se pasa el audio por Drama3 para comprobar si la etiqueta generada coincide con la solicitada, midiendo F1 por etiqueta.
- Control de calidad de locuciones en malayo e inglés de Malasia: el modelo detecta si una voz sintética ha incluido risas, suspiros, toses o carraspeos en el punto correcto, con tasas de acierto del 98 % en `[laughs]`, 92 % en `[sighs]`, 99 % en `[clears throat]` y 97 % en `[coughs]`.
- Etiquetado de audio de drama o doblaje: al transcribir un clip y añadir la etiqueta de interpretación y los sonidos, se obtiene un guion anotado reutilizable como prompt para una nueva síntesis.
- Detección de susurros en corpus de audio: con un 94 % de recall en Expresso y un 100 % en clips generados, sirve para filtrar o clasificar pasajes susurrados en archivos de ficción sonora.
- Investigación paralingüística comparada: permite reproducir las evaluaciones F1 sobre Expresso, CREMA-D y NonverbalTTS y comparar el comportamiento entre voces sintéticas y actores reales.
- Depuración de fallos en texto a voz multilingüe de Malasia: sobre 160 clips de las voces malasias de Tiny-TTS, el modelo detecta etiquetas de emoción en el 31 % de los casos, útil para medir la fidelidad del control emocional en ese modelo TTS.
- Verificación de pipelines de subtitulado con anotación sonora: al emitir marcas como `[sighs]` o `[cries]`, puede alimentar pipelines que requieran pistas de accesibilidad o guiones con efectos de sonido vocales.

## Benchmarks y rendimiento

La model card reporta medias de F1 por etiqueta y errores de palabra (WER) frente al modelo base Gemini-Expressive-Tags-Whisper-Large-V3. No se reportan MMLU, HumanEval ni GSM8K, que no aplican a una tarea ASR.

| Conjunto | Drama3 (media F1) | Gemini-Expressive-Tags (media F1) | WER Drama3 | WER Gemini |
|---|---:|---:|---:|---:|
| Habla generada, sonidos (837 clips) | 76 | 54 | 0,2 % | 0,3 % |
| Habla generada, emociones y susurro (837 clips) | 75 | 22 | 0,2 % | 0,3 % |
| Expresso, grabado (3.000 clips) | 75 | 38 | 6,4 % | 5,7 % |
| CREMA-D, grabado (7.442 clips) | 30 | 25 | 2,1 % | 2,2 % |
| NonverbalTTS, grabado (359 clips) | 63 | 66 | 8,5 % | 8,3 % |

Desglose destacado de sonidos en habla generada (recall/precisión):

| Sonido | Clips | Drama3 | Gemini-Expressive-Tags |
|---|---:|---:|---:|
| `[breathes]` | 127 | 88 / 93 | 94 / 44 |
| `[laughs]` | 124 | 98 / 100 | 100 / 80 |
| `[sighs]` | 72 | 82 / 91 | 43 / 67 |
| `[cries]` | 47 | 81 / 97 | 36 / 89 |
| `[gasps]` | 21 | 19 / 44 | 5 / 14 |
| `[groans]` | 9 | 56 / 83 | 44 / 100 |

En la versión anterior, sobre clips generados no vistos, Drama3 v1 detectaba `[laughs]` en el 94 % de 495 clips, `[sighs]` en el 88 % de 146, `[clears throat]` en el 0 % de 154 y `[coughs]` en el 21 % de 118; esta versión sube a 98 %, 92 %, 99 % y 97 % respectivamente. En 344 clips sin sonido, la versión actual inserta uno en 2 casos.

Sobre emociones en habla generada: felicidad 88/73, enfado 76/84, tristeza 85/81, miedo 79/59, sorpresa 70/79, asco 50/33 y susurro 100/100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. En fp32, 1.543.490.560 parámetros equivalen a unos 6,2 GB de pesos, coherente con el tamaño del repositorio; no se documentan cifras medidas de VRAM ni de cuantización.
- GPU recomendadas: no disponible. El tamaño de Whisper large-v3 suele requerir aceleradores con al menos 8-10 GB en precisión reducida, pero la fuente no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible en la fuente.
- Opciones de despliegue: `transformers` (librería indicada en el Hub) y endpoints compatibles del Hub (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La única comparación documentada es con su modelo base, Gemini-Expressive-Tags-Whisper-Large-V3.

| Característica | Drama3-Expressive-Tags-Whisper-Large-V3 | Gemini-Expressive-Tags-Whisper-Large-V3 |
|---|---|---|
| Parámetros | 1.543.490.560 | no disponible en la información (misma familia Whisper large-v3) |
| Contexto | no disponible | no disponible |
| Salida de etiquetas | 59 prompts (`neutral` incluido) + sonidos | 6 emociones, 5 modos de habla + sonidos |
| Idiomas de entrenamiento de etiquetas | Malayo e inglés | Malayo, inglés y otros |
| F1 medio, sonidos en habla generada | 76 | 54 |
| F1 medio, emociones y susurro en habla generada | 75 | 22 |
| F1 medio en Expresso | 75 | 38 |
| F1 medio en CREMA-D | 30 | 25 |
| F1 medio en NonverbalTTS | 63 | 66 |
| Licencia | Fish Audio Community License | no disponible |

No hay datos publicados en la información disponible sobre otros modelos comparables (por ejemplo, Whisper large-v3 original u otros clasificadores de emoción) más allá de los conjuntos de referencia citados.

## Limitaciones y advertencias

- Sesgos de evaluación: el modelo está optimizado para clips generados con prompts similares a los suyos; en voces sintéticas ajenas (las voces malasias de Tiny-TTS) solo acierta la emoción solicitada en el 31 % frente al 69 % del modelo base, y escribe `shouting` en la mayoría de clips enfadados.
- Confusión de emociones en voz grabada: en CREMA-D detecta el 29 % de los clips de enfado frente al 61 % del modelo base, y tanto miedo como asco se detectan en un 5 % o menos. Las lecturas neutras se clasifican como felices en el 38 % de 600 clips de Expresso.
- Riesgo de salida malformada: en 40 de 359 clips de NonverbalTTS omite el prompt o no cierra el corchete, por lo que conviene validar la salida en producción.
- Alucinación de sonidos: en 344 clips sin sonido, inserta uno en 2 casos.
- Limitación de idiomas: solo soporta malayo e inglés de Malasia; no se documenta comportamiento fiable en otras lenguas.
- Licencia: se distribuye bajo Fish Audio Community License (`license: other`), no una licencia open source estándar; es necesario revisar los términos del fichero LICENSE antes de cualquier uso comercial o redistribución.
- Longitud de contexto y cuantizaciones no documentadas: hay que asumir los límites estándar de Whisper large-v3 si no se confirman en pruebas propias.
- Uso previsto restringido: la propia model card indica que se usa para comprobar si un TTS que acepta esos prompts actúa como se pide, no como ASR generalista ni como clasificador emocional de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Drama3-Expressive-Tags-Whisper-Large-V3
- Modelo base: https://huggingface.co/Scicom-intl/Gemini-Expressive-Tags-Whisper-Large-V3
- Tiny-TTS (voces malasias citadas): https://huggingface.co/Scicom-intl/Tiny-TTS
- Dataset Expresso: https://huggingface.co/datasets/ylacombe/expresso
- Dataset CREMA-D: https://huggingface.co/datasets/AbstractTTS/CREMA-D
- Dataset NonverbalTTS: https://huggingface.co/datasets/deepvk/NonverbalTTS
- Licencia: fichero LICENSE del repositorio del modelo
