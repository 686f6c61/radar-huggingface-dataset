# uabbas79/quran-phoneme-w2v-bert

## Resumen

`uabbas79/quran-phoneme-w2v-bert` es un modelo de reconocimiento automático de voz especializado en fonemas de recitación coránica (lectura Hafs 'an 'Asim), desarrollado por el usuario uabbas79 y fine-tuneado a partir de `facebook/w2v-bert-2.0`. Su tarea no es transcribir texto árabe convencional, sino emitir la secuencia de fonemas recitados —incluidas vocales cortas, longitud vocálica y sukun— y señalar qué palabra se ha recitado de forma distinta a cualquiera de sus lecturas legales (tajwid).

El modelo tiene 605.722.475 parámetros (aproximadamente 606M), arquitectura `Wav2Vec2BertForCTC`, entrada de audio mono a 16 kHz y una trama de salida cada 40 ms. El vocabulario de salida son los 43 símbolos fonéticos de `obadx/muaalem-model-v3_2` (blank = `[PAD]` = 0). Se distribuye con licencia MIT y soporte para la librería `transformers`.

La relevancia actual reside en su enfoque de verificación de recitación: además del modelo base CTC, el repositorio incluye cabezales auxiliares (`mid_head/`, `rvc_head/`, `reloc_head.json`) y modelos add-on (`add_h1c/`, `add_h2p/`) que permiten detectar errores de vocalización o longitud vocálica sin necesidad de conocer previamente la aleya, localizándola a partir del propio audio (6.236 ayat indexadas en `quran_lattice.json.gz`). La versión actual v4.6 reporta un PER de test del 0,54 % y un 1,24 % de recitaciones marcadas erróneamente con umbral 0,3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (wav2vec2-bert) |
| Parametros totales | 605.722.475 (~606M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio mono a 16 kHz; una trama de salida cada 40 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe, recitación coránica Hafs 'an 'Asim) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 12,2 GB |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2BertForCTC` de 606M parámetros, fine-tuneado desde `facebook/w2v-bert-2.0`. La entrada es audio mono a 16 kHz y la salida es una secuencia de fonemas con una trama cada 40 ms. El vocabulario de salida corresponde a los 43 símbolos fonéticos de `obadx/muaalem-model-v3_2` (`vocab.json`), con `[PAD]` como token blank en el índice 0. Las vocales largas se representan como letra madd repetida (por ejemplo `َاا`).

El entrenamiento se organiza en tres etapas documentadas en la model card: v1 (stage 1) con recitación de estudio; v2 (stage 2) con entrenamiento continuado sobre grabaciones de aplicación del dataset `tarteel-ai/tlog`; y v4 (stage 3) con más recitadores de `fawazahmed0/quran-audio`, entrenamiento para audio de banda limitada y una nueva normalización de características. También se emplea `obadx/muaalem-annotated-v3`. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo RLHF o DPO.

Como innovaciones técnicas destacan los cabezales auxiliares: `mid_head/` (6,3M parámetros, CTC sobre capas intermedias), `rvc_head/` (6,3M parámetros, para distinguir errores reales de voz correcta) y `reloc_head.json` (modelo logístico de 10 características que reubica la marca de error sin añadir ni quitar marcas). Además, `inference.py` incorpora la localización automática de la aleya mediante `quran_lattice.json.gz` (6.236 ayat) y una comprobación opcional de qalqala (`qalqala_head.json`).

## Capacidades

- Reconocimiento de fonemas de recitación coránica en árabe (lectura Hafs 'an 'Asim), incluyendo vocales cortas, longitud vocálica (madd) y sukun.
- Transcripción de audio sin necesidad de conocer la aleya de antemano.
- Localización automática de la aleya a partir de la recitación (v4.3.2 en adelante, sobre las 6.236 ayat).
- Detección y marcado de palabras recitadas de forma distinta a las lecturas legales (tajwid), con umbral de puntuación configurable (0,078 en v4/v4.1).
- Verificación con aleya proporcionada mediante `--manifest`.
- Modo de transcripción libre mediante `--free`.
- Cabezales auxiliares para confirmar o añadir marcas de vocal o longitud vocálica (`mid_head/`, `add_h1c/`, `add_h2p/`).
- Segundo cabezal para discriminar errores reales frente a voz correcta (`rvc_head/`).
- Reubicación de marcas mediante `reloc_head.json`.
- Comprobación opcional de qalqala en la letra dal (`--qalqala`).
- Soporte de audio de banda limitada (entrenado para ello en la etapa 3).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR fonético.

## Casos de uso

- Verificación de recitación en aplicaciones de aprendizaje del Corán: el modelo emite los fonemas recitados y marca la palabra con desviación respecto a las lecturas legales, lo que permite dar retroalimentación al estudiante sin que este indique la aleya, gracias a la localización automática sobre 6.236 ayat.
- Corrección de tajwid en tiempo de práctica: con `--manifest` y la aleya conocida, el sistema compara la recitación con la lectura legal y señala errores de vocalización o longitud vocálica con un PER de test del 0,54 %.
- Evaluación automática de recitadores en plataformas de audio coránico: el modelo puede procesar grabaciones de distintos recitadores (entrenado con `fawazahmed0/quran-audio` y `tarteel-ai/tlog`) y generar un veredicto por palabra.
- Control de calidad en la producción de audiolibros coránicos: detección de errores de recitación antes de publicar, usando el umbral de 0,078 y la opción de marcar como máximo una palabra por recitación.
- Investigación en fonética árabe y tajwid: el modelo produce una transcripción fonética de 43 símbolos que puede usarse para estudiar realizaciones de vocales, madd y sukun en corpus de recitación.
- Integración en pipelines de aplicaciones móviles de recitación: la inferencia con `inference.py` admite audio de banda limitada (entrenado para ello en la etapa 3), lo que facilita su uso con micrófonos de teléfono.
- Detección de errores en recitaciones con ruido o silencios: la comprobación de qalqala se retrenó en v4.2.2 para ser más estable con silencio o ruido antes y después de la recitación.

## Benchmarks y rendimiento

La model card proporciona métricas de PER de test y porcentaje de recitaciones marcadas erróneamente (umbral 0,3) por versión:

| Version | PER de test | Recitaciones marcadas erroneamente (thr 0,3) |
|---|---|---|
| v4.6 (actual) | 0,54 % | 1,24 % |
| v4.5 | 0,54 % | 1,24 % |
| v4.4 | 0,54 % | 1,24 % |
| v4.3.2 | 0,54 % | 1,24 % |
| v4.3.1 | 0,54 % | 1,24 % |
| v4.3 | 0,54 % | 1,24 % |
| v4.2.2 | 0,54 % | 1,24 % |
| v4.2.1 | 0,54 % | 1,24 % |
| v4.2 | 0,54 % | 1,24 % |
| v4.1 | 0,61 % | 1,57 % |
| v4 | 0,61 % | 1,57 % |
| v3 | 1,22 % | 2,25 % |
| v2 | 1,22 % | 2,19 % |
| v1 | 1,44 % | 2,58 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas con otros modelos de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 606M parámetros en safetensors, el peso en fp32 ronda los 2,4 GB y en fp16/bf16 aproximadamente 1,2 GB, pero no se documenta el consumo real ni opciones de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo indica que el scoring del segundo cabezal se ejecuta en GPU cuando está disponible (aproximadamente 2x más rápido).
- Opciones de despliegue: librería `transformers` con `inference.py` del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce que la salida es una trama cada 40 ms y que el scoring del segundo cabezal es aproximadamente 2x más rápido en v4.6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uabbas79/quran-phoneme-w2v-bert | 605.722.475 | no disponible | ASR fonético de recitación coránica | MIT | Hugging Face (737 descargas) |
| facebook/w2v-bert-2.0 | no disponible en la información | no disponible | ASR multilingüe base | no disponible | Hugging Face (modelo base) |
| obadx/muaalem-model-v3_2 | no disponible en la información | no disponible | Modelo de fonemas árabes (proveedor del vocabulario de 43 símbolos) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a la lectura Hafs 'an 'Asim; no se documenta soporte para otras lecturas o riwayat.
- El idioma soportado es únicamente árabe (`ar`); no hay capacidades multilingües.
- La detección de errores depende de umbrales (0,078 para el verificador; 0,03/0,04 para los add-on) y de cabezales auxiliares; la model card reporta un 1,24 % de recitaciones marcadas erróneamente con umbral 0,3, por lo que existen falsos positivos.
- Las versiones v4 y posteriores requieren su propio `inference.py` porque cambió la normalización de características; usar scripts de versiones anteriores con pesos v4 puede dar resultados incorrectos.
- El modelo no transcribe texto árabe convencional, sino fonemas; su salida no es directamente legible como texto coránico.
- No se documentan sesgos específicos, riesgos de alucinación textual (la salida es fonética) ni restricciones de licencia para uso comercial más allá de la licencia MIT.
- El tamaño del repositorio (12,2 GB) incluye múltiples versiones, cabezales y archivos auxiliares; conviene descargar solo los artefactos necesarios.
- No se documentan requisitos de hardware ni opciones de cuantización, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo proveedor del vocabulario: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset: https://huggingface.co/datasets/fawazahmed0/quran-audio
