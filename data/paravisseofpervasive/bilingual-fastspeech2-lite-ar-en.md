# ParavisseOfPervasive/bilingual-fastspeech2-lite-ar-en

## Resumen

Bilingual FastSpeech2-Lite (AR + EN) v2 es un sistema de síntesis de voz (TTS) bilingüe árabe-inglés desarrollado por ParavisseOfPervasive y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo acústico FastSpeech2 reducido (8,30 M de parámetros, `d_model=256`, 4 bloques de encoder y 4 de decoder FFT) entrenado desde cero, es decir, sin pesos preentrenados, con un presupuesto de cómputo limitado propio de Google Colab (3015 pasos, 18 minutos de bucle de entrenamiento).

El problema que aborda es la construcción de una línea base bilingüe reproducible para TTS en árabe vocalizado e inglés sin depender de checkpoints comerciales ni de vocoders preentrenados: la salida acústica se convierte a audio mediante Griffin-Lim a 48 iteraciones. El modelo trabaja con una tokenización unificada en IPA (espeak-ng, sin marcas de estrés, vocabulario de 97 símbolos) sobre 89,93 minutos de árabe vocalizado (MBZUAI/ClArTTS) y 89,89 minutos de inglés (LJSpeech-1.1), balanceados al 50/50 por duración a 22 050 Hz.

Su relevancia es metodológica más que de producto: documenta de forma explícita el pipeline de alineamiento forzado (OnlineAlignerV2 con prior Beta-Binomial, CTCLoss forward-sum, Guided Attention Loss y Viterbi/MAS) y las métricas de validación, lo que lo convierte en un punto de partida auditable para experimentos bilingües de bajo coste y en un caso de estudio de entrenamiento from-scratch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2-Lite (transformer no autorregresivo con predicción de duración), tipo "Lite": `d_model=256`, 4 bloques FFT de encoder y 4 de decoder, `dropout=0.2` |
| Parametros totales | 8,30 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: TTS no autorregresivo; limite de audio de entrenamiento `max_audio_sec=10.5s`) |
| Tipos de cuantizacion | no disponible; el pipeline previsto es PyTorch con pesos float y vocoder Griffin-Lim (48 iteraciones) |
| Idiomas soportados | árabe vocalizado (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (librería `pytorch`); no se indica checkpoint GGUF/ONNX; tamaño del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia FastSpeech2: un encoder de espectrograma de fonemas (representados como tokens IPA) que predice duraciones y prosodia de forma no autorregresiva y alimenta un decoder compuesto por bloques FFT. La configuración es reducida ("Lite"), con dimensión oculta de 256, 4 bloques en encoder y 4 en decoder y dropout de 0,2; la salida acústica se sintetiza con Griffin-Lim de 48 iteraciones, sin vocoder neuronal preentrenado.

El entrenamiento parte de pesos inicializados aleatoriamente (`from-scratch`) y usa 89,93 minutos de árabe vocalizado de `MBZUAI/ClArTTS` y 89,89 minutos de inglés de `LJSpeech-1.1`, igualados por duración. El audio se procesa a 22 050 Hz con `f_max=11025.0 Hz` y un máximo de 10,5 segundos por clip. La innovación técnica principal es el alineador `OnlineAlignerV2`, que acota el alineamiento textual-auditivo combinando un prior Beta-Binomial, la función CTCLoss en forma forward-sum, Guided Attention Loss y alineamiento Viterbi/MAS, lo que permite obtener duraciones utilizables sin un alineador forzado externo. El modelo se entrenó durante 3015 pasos (18 minutos de bucle, `skipped_nan=0`), seleccionando el checkpoint del paso 3015 con puntuación 1,2759 y `val_mel=0,5496`.

## Capacidades

- Síntesis de voz acústica no autorregresiva a partir de texto en árabe vocalizado o inglés, con longitud de locución acotada al régimen de entrenamiento (clips de hasta 10,5 s).
- Tokenización unificada en IPA mediante espeak-ng sin marcas de estrés (`vocab_size=97`, `min_freq=2`), lo que permite un único front-end fonético para ambos idiomas.
- Alineamiento interno de fonemas y duraciones (`OnlineAlignerV2`) durante el entrenamiento, con métricas de diagnóstico (`diag_ar=94,8%`, `diag_en=97,0%`).
- Generación de audio sin dependencias de vocoder preentrenado, usando Griffin-Lim de 48 iteraciones.
- No soporta tool calling, function calling, uso agéntico, razonamiento de múltiples pasos, visión ni audio de entrada; la tarea del modelo es exclusivamente text-to-speech.
- Capacidad multilingüe restringida a los dos idiomas del corpus (ar, en), sin traducción ni cambio de código más allá de lo que cubran los datos de entrenamiento.

## Casos de uso

- Línea base reproducible para I+D en TTS bilingüe: sirve como punto de partida controlado (8,30 M de parámetros, 3015 pasos) para comparar mejoras del alineador, del vocoder o de la tokenización sin arrastrar el coste de un checkpoint preentrenado.
- Evaluación de pipelines de alineamiento forzado: el modelo documenta con métricas (`val_mel=0,5496`; `diag_ar=94,8%`; `diag_en=97,0%`) cómo se comporta `OnlineAlignerV2` sobre datos de dos idiomas y sirve para estudiar la estabilidad del CTCLoss forward-sum frente al alineamiento Viterbi/MAS.
- Prototipado de asistentes de lectura o avisos en árabe vocalizado e inglés: los clips de entrenamiento limitados a 10,5 s permiten generar avisos cortos o frases de locución predecible, con un front-end IPA único para ambos idiomas.
- Investigación sobre Griffin-Lim como vocoder de referencia: permite aislar el error del modelo acústico frente al del vocoder, útil al preparar comparativas con vocoders neuronales.
- Docencia y formación en modelos de voz: caso de estudio completo y corto (18 minutos de entrenamiento) para explicar predicción de duración, alineamiento y espectrogramas mel en un entorno de recursos modestos.
- Demos y aplicaciones de bajo consumo: por su tamaño, puede integrarse en notebooks o entornos donde no sea viable cargar modelos de TTS de cientos de millones de parámetros, siempre que la calidad acústica de Griffin-Lim sea aceptable.
- Evaluación de calidad y sesgo de corpora: al equilibrar por duración ClArTTS y LJSpeech, resulta útil para medir el impacto de la mezcla 50/50 en la calidad por idioma (mel AR 0,4846 frente a EN 0,6146).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de validación:

| Metrica | Valor |
|---|---|
| `val_mel` global | 0,5496 |
| `val_mel` arabe | 0,4846 |
| `val_mel` ingles | 0,6146 |
| `diag_ar` | 94,8% |
| `diag_en` | 97,0% |
| Pasos completados | 3015 |
| `skipped_nan` | 0 |
| Puntuacion del mejor checkpoint | 1,2759 |

## Requisitos de hardware

- Inferencia en CPU viable: 8,30 M de parámetros en float32 ocupan del orden de decenas de MB, y el coste dominante es Griffin-Lim (48 iteraciones por clip), no la red neuronal. No hay cifras oficiales de VRAM ni de latencia publicadas.
- GPU consumer: cabe holgadamente en cualquier GPU con más de 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4060, RTX 4090); el repositorio de 0,9 GB incluye también artefactos de entrenamiento, no solo los pesos.
- GPU de datacenter: no son necesarias; A100/H100 solo tendrían sentido para reentrenar el modelo o escalar el pipeline.
- Opciones de despliegue: PyTorch nativo (etiqueta `library_name: pytorch`); no se documentan exports a ONNX, TorchScript, GGUF, vLLM, TGI, llama.cpp ni Ollama, ni pesos aptos para esos runtimes.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica estarán gobernadas por el número de iteraciones de Griffin-Lim y la duración del clip objetivo (máximo de entrenamiento 10,5 s a 22 050 Hz).

## Comparativa con modelos similares

| Aspecto | Bilingual FastSpeech2-Lite (AR+EN) | No disponible: alternativas TTS de referencia | No disponible: alternativas AR-specific |
|---|---|---|---|
| Parametros | 8,30 M | no disponible | no disponible |
| Contexto / longitud de audio | clips de hasta 10,5 s (entrenamiento) | no disponible | no disponible |
| Rendimiento | no disponible (solo `val_mel=0,5496`) | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face, 50 descargas, 0 likes | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (TTS bilingüe árabe-inglés de tamaño reducido), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Calidad acústica limitada por diseño: el vocoder es Griffin-Lim de 48 iteraciones y la red tiene 8,30 M de parámetros con 3015 pasos de entrenamiento; es una línea base, no un sistema de producción.
- Canal vocálico no natural: Griffin-Lim introduce artefactos característicos (ruido de fase, zumbido) que no se corrigen con pesos preentrenados porque, por definición, el experimento es from-scratch.
- Duración de los enunciados: el modelo solo vio clips de hasta 10,5 segundos; generar locuciones largas de una sola pasada queda fuera de su régimen de entrenamiento y requerirá particionado del texto.
- Desequilibrio observado entre idiomas: la mel de validación en inglés (0,6146) es peor que en árabe (0,4846) pese al balance 50/50 por duración, lo que sugiere menor ajuste o mayor variabilidad prosódica en inglés; conviene CV de validación por idioma.
- Dependencia de texto vocalizado en árabe: el corpus ClArTTS aporta diacríticos; el comportamiento con árabe sin vocalizar no está documentado y no debe asumirse.
- Cómputo de reproducción mínimo: 3015 pasos equivalen a un modelo muy poco entrenado; las métricas reportadas son internas del autor y no hay comparación con baselines publicados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero los datos de origen (ClArTTS y LJSpeech-1.1) tienen sus propios términos de uso que deben verificarse antes de un despliegue comercial con audio derivado.
- Riesgo de alucinación y fallos de pronunciación: los sistemas TTS no autorregresivos que predicen duraciones pueden producir saltos, silencios anómalos o fonemas mal alineados cuando el texto contiene nombres propios, números o préstamos no representados en el vocabulario IPA de 97 símbolos.
- Metadatos de adopción nula: 50 descargas y 0 likes; no hay evidencia de uso en producción ni informes de terceros sobre robustez.
- La model card no documenta sesgos demográficos ni de acento; el modelo se entrenó con hablantes del corpus de origen y su voz resultante refleja esos datos.

## Enlaces

- Hugging Face: https://huggingface.co/ParavisseOfPervasive/bilingual-fastspeech2-lite-ar-en
- Corpus árabe citado: MBZUAI/ClArTTS (referencia dentro de la model card; no se proporciona URL directa en la información disponible)
- Corpus inglés citado: LJSpeech-1.1 (referencia dentro de la model card; no se proporciona URL directa en la información disponible)
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
