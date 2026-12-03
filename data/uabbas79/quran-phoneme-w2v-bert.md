# uabbas79/quran-phoneme-w2v-bert

## Resumen

El modelo `uabbas79/quran-phoneme-w2v-bert` es un sistema de reconocimiento automático de fonemas diseñado específicamente para la recitación del Corán según la lectura Hafs 'an 'Asim. Desarrollado por el usuario uabbas79, se trata de un ajuste fino de `facebook/w2v-bert-2.0` con 606 millones de parámetros que transcribe los sonidos recitados (incluyendo vocales cortas, longitud vocálica y sukun) a una secuencia de 43 símbolos fonéticos, sin necesidad de conocer previamente el texto del versículo (ayah).

La relevancia del modelo radica en su especialización extrema: no es un ASR genérico de árabe, sino un sistema entrenado para capturar las reglas de tajweed (recitación correcta) y detectar desviaciones respecto a las lecturas legales canónicas. Alcanza un error de fonema (PER) del 0,54 % en su versión actual v4.2.1, con solo un 1,24 % de recitaciones correctas marcadas erróneamente como incorrectas a un umbral de 0,3.

Arquitectónicamente emplea `Wav2Vec2BertForCTC` con decodificación CTC codiciosa, procesa audio mono a 16 kHz y genera un fotograma de salida cada 40 ms. Se distribuye bajo licencia MIT y está orientado a aplicaciones de verificación de recitación, aprendizaje asistido y herramientas de corrección de tajweed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (transformer convolucional + atención, CTC) |
| Parametros totales | 605.722.475 (606M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio, no de texto; salida un fotograma cada 40 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (recitación coránica, Hafs 'an 'Asim) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo 7,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0`, un modelo preentrenado de reconocimiento de voz que combina extractores convolucionales de características con atención transformer. Sobre esta base se ha aplicado un ajuste fino supervisado con cabeza CTC (`Wav2Vec2BertForCTC`) para predecir los 43 símbolos fonéticos definidos en el vocabulario de `obadx/muaalem-model-v3_2`, donde el token blank es `[PAD]` (índice 0). La entrada es audio mono a 16 kHz y la salida es una secuencia de fonemas con una resolución temporal de 40 ms por fotograma.

El entrenamiento se ha realizado en tres etapas incrementales documentadas por el autor. La etapa 1 (v1) usó únicamente recitación de estudio; la etapa 2 (v2) continuó el entrenamiento con grabaciones de aplicación (`tarteel-ai/tlog`); la etapa 3 (v4) incorporó más recitadores de `fawazahmed0/quran-audio`, entrenamiento para audio de banda limitada y una nueva normalización de características. Los conjuntos de datos empleados incluyen `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`. No se documenta el número exacto de tokens de audio ni la composición porcentual del dataset. La versión v4.2.1 añade una comprobación opcional de qalqala en la letra dal mediante un clasificador logístico independiente entrenado sobre estados de la capa 20 del modelo, con 192 hablantes de entrenamiento y 96 de test (Surat al-Ikhlas).

## Capacidades

- Transcripción fonética de recitación coránica en árabe (lectura Hafs 'an 'Asim) a 43 símbolos fonéticos, incluyendo vocales cortas, longitud vocálica (madd, representado como letra repetida, p. ej. `َاا`) y sukun.
- Detección de desviaciones respecto a las lecturas legales: cuando se proporciona el texto del ayah (modo `--manifest`), el modelo señala palabras recitadas de forma distinta a cualquier lectura legal.
- Eliminación de reinicios del recitador: el script `inference.py` detecta y elimina repeticiones de pasajes de al menos 6 fonemas, conservando las repeticiones que forman parte del texto del ayah (p. ej. 24:40).
- Verificación de qalqala en la letra dal (opcional, v4.2.1): clasificador auxiliar que estima la probabilidad de que la qalqala esté ausente o débil en sitios legales.
- Salida en dos formatos: cadena de fonemas propia del modelo y la misma en tokens del Quran Tajweed Benchmark (`tj3`).
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni modo thinking.
- Capacidad multilingüe limitada al árabe coránico; no se documentan otras lenguas.

## Casos de uso

- Verificación de recitación en aplicaciones de aprendizaje: el modelo transcribe la recitación del alumno y, con el texto del ayah, señala palabras que se desvían de las lecturas legales, permitiendo correcciones automáticas de tajweed en tiempo casi real (un fotograma cada 40 ms).
- Corrección de qalqala en dal: el clasificador auxiliar permite a profesores y estudiantes detectar qalqala ausente o débil en palabras concretas, con una tasa de detección del 47 % a un 8 % de falsas alarmas (umbral por defecto) o del 61 % a un 14 % (umbral `fa10`).
- Herramientas de memorización (hifz): al eliminar reinicios del recitador y conservar repeticiones legítimas del texto, el modelo genera transcripciones limpias útiles para comparar la recitación memorizada con el texto canónico.
- Investigación en fonética árabe y tajweed: la salida de 43 fonemas con resolución de 40 ms permite análisis cuantitativos de duración vocálica, sukun y qalqala en corpus de recitación.
- Evaluación automática de recitadores en plataformas de contenido: integración del pipeline de puntuación (`score_v4_bench.py`) para marcar palabras candidatas a error con un umbral configurable (0,078 por defecto) y una sola marca por recitación.
- Transcripción de archivos de audio coránico para indexación y búsqueda: el modelo convierte recitaciones de `fawazahmed0/quran-audio` u otras fuentes en secuencias fonéticas consultables, sin requerir el texto del ayah.
- Docencia asistida por ordenador: generación de transcripciones fonéticas de referencia para materiales didácticos de tajweed, con la ventaja de que el modelo escribe qalqala casi siempre que la dal la requiere, sirviendo como plantilla de lo esperado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Quran Tajweed Benchmark y datos propios):

| Versión | PER en test | Recitaciones correctas marcadas erróneamente (umbral 0,3) |
|---|---|---|
| v4.2.1 (actual) | 0,54 % | 1,24 % |
| v4.2 | 0,54 % | 1,24 % |
| v4.1 | 0,61 % | 1,57 % |
| v4 | 0,61 % | 1,57 % |
| v3 | 1,22 % | 2,25 % |
| v2 | 1,22 % | 2,19 % |
| v1 | 1,44 % | 2,58 % |

Comprobación de qalqala en dal (Surat al-Ikhlas, hablantes no vistos en entrenamiento):

| Métrica | Transcripción del modelo (v4.2) | Comprobación de qalqala |
|---|---|---|
| Separación entre qalqala ausente/débil y correcta (AUC) | 0,72 | 0,87 |
| Qalqala ausente/débil detectada, umbral por defecto (`fa5`) | — | 47 % con 8 % de falsas alarmas |
| Igual, `--qalqala_threshold fa10` | — | 61 % con 14 % de falsas alarmas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de ASR fonético especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 606M parámetros en fp32 se requieren aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y audio. En fp16/BF16 bajaría a unos 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen sobrado. Para procesamiento por lotes de audio largo conviene mayor memoria.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; incluso en 8 GB con fp16.
- Opciones de despliegue: `transformers` (versión >= 4.46) con `torchaudio` y `soundfile`; el autor proporciona `inference.py`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM de texto, no a CTC de audio).
- Latencia y throughput estimados: no disponibles. La resolución de salida es de un fotograma cada 40 ms, lo que da una idea de la granularidad temporal, pero no del coste computacional por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uabbas79/quran-phoneme-w2v-bert | 606M | Audio 16 kHz, salida cada 40 ms | Fonemas coránicos + tajweed | MIT | Hugging Face (164 descargas) |
| obadx/muaalem-model-v3_2 | no disponible | Audio | Fonemas coránicos (vocabulario de referencia) | no disponible | Hugging Face |
| facebook/w2v-bert-2.0 | no disponible | Audio 16 kHz | ASR multilingüe genérico | no disponible | Hugging Face |
| Whisper (variantes) | 39M–1,55B | Audio 16 kHz, ventanas de 30 s | ASR multilingüe genérico | MIT (variantes) | OpenAI / Hugging Face |

La comparación con `obadx/muaalem-model-v3_2` es directa porque este modelo define el vocabulario de 43 fonemas que emplea el modelo evaluado. Frente a `facebook/w2v-bert-2.0`, la diferencia es la especialización: el modelo base es ASR genérico multilingüe, mientras que este ajuste fino está entrenado exclusivamente para recitación coránica con tajweed. Frente a Whisper, la ventaja es la granularidad fonética y la detección de desviaciones legales, capacidades que Whisper no ofrece de forma nativa.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con la lectura Hafs 'an 'Asim; no cubre otras lecturas (qira'at) del Corán.
- Riesgo de alucinación: el modelo escribe qalqala casi siempre que la dal la requiere, independientemente de si el recitador la ejecutó, por lo que su transcripción no puede mostrar una qalqala ausente; para eso existe el clasificador auxiliar opcional.
- Limitaciones de contexto o idioma: solo árabe coránico; no se documenta rendimiento en árabe coloquial, moderno estándar ni otras lenguas. La comprobación de qalqala solo cubre la letra dal (no ق ط ب ج) y solo se entrenó con una sura (al-Ikhlas), por lo que una marca debe tratarse como indicio para volver a escuchar.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `facebook/w2v-bert-2.0` puede tener sus propias condiciones que conviene verificar.
- Caveats para producción: la versión v4 requiere su propio `inference.py` (cambió la normalización de características); versiones anteriores necesitan el suyo. El umbral de veredicto por palabra es 0,078 y en v4.1 se marca como máximo una palabra por recitación. El modo `--manifest` requiere el texto del ayah para conservar repeticiones legítimas. El rendimiento se ha medido en el Quran Tajweed Benchmark, no en dominios generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Vocabulario de fonemas de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset de anotación: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset de grabaciones de aplicación: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset de audio coránico: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Quran Tajweed Benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
