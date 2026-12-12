# nphearum/PsarAI-Transcribe-2B

## Resumen

PsarAI-Transcribe-2B es un modelo de reconocimiento automático del habla (ASR) de 2.147 millones de parámetros desarrollado por nphearum como un ajuste fino independiente sobre CohereLabs/cohere-transcribe-2.0. Su aportación principal es incorporar el jemer (khmer) a un modelo base que cubría 14 idiomas pero no incluía esta lengua, y hacerlo especialmente robusto en habla que mezcla jemer con inglés o francés dentro de la misma frase (code-switching).

El modelo resuelve un problema concreto: el modelo base transcribía el habla en jemer como sonidos romanizados o palabras inglesas con aspecto similar, al carecer de tokens jemer en su vocabulario. PsarAI añade los 78 caracteres jemer al vocabulario BPE (un token por carácter en lugar de tres tokens por carácter vía bytes UTF-8) y entrena la etiqueta de idioma `<|km|>`, que ya existía en el modelo base pero no se usaba.

Es relevante para aplicaciones de transcripción en camboyano y en entornos bilingües jemer-inglés/francés, un caso frecuente en organismos internacionales, ONG y medios de comunicación en Camboya. La contrapartida es un aumento del error en los 14 idiomas originales (entre 1,2 y 4 veces el CER del modelo base), por lo que solo tiene sentido si se necesita jemer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (cohere_asr_v2), 48 capas de encoder |
| Parámetros totales | 2.147.348.855 (2B) |
| Parámetros activos | No aplica (no es MoE) |
| Parámetros entrenados en el fine-tune | 643M (decoder completo + 12 de 48 capas del encoder) |
| Longitud de contexto | Audio de hasta 35 s por segmento; audio más largo se divide y se recompone automáticamente |
| Tipos de cuantización | No disponible (pesos en safetensors bfloat16) |
| Idiomas soportados | km, en, fr, de, es, it, pt, nl, pl, el, vi, ar, ko, ja, zh (15) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 8,7 GB |
| Dependencias | transformers desde main (Python 3.11+), kernels >=0.19.1,<0.20 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo speech-seq2seq (clase `CohereAsrV2ForConditionalGeneration`) con 48 capas de encoder. El ajuste fino entrenó el decoder completo y las 12 capas superiores del encoder (643M parámetros en total); las 36 capas inferiores del encoder quedaron congeladas. La innovación principal está en el tokenizador: se añadieron 78 caracteres jemer al vocabulario BPE, de modo que el jemer pasa de 3 tokens por carácter (bytes UTF-8) a 1 token por carácter, mientras el resto de idiomas tokeniza exactamente igual que antes. Cada embedding nuevo se inicializó como la media de los embeddings de los byte-tokens de su carácter.

Los datos de entrenamiento suman 205 horas de jemer (clips de hasta 20 s, etiqueta `km`): 165 h del Digital Divide Data Khmer speech dataset (CC-BY-SA-4.0), 4 h del train de FLEURS Khmer (CC-BY-4.0) y 36 h de habla sintética de una sola voz en jemer, jemer+inglés y jemer+francés generada con VoxCPM2. Para evitar el olvido catastrófico se añadieron 94 h de "rehearsal" (entre 4,7 y 7,3 h por idioma) usando las propias transcripciones del modelo base sobre audio de FLEURS train, VoxPopuli (CC0), People's Speech (CC-BY-SA-4.0) y Multilingual LibriSpeech (CC-BY-4.0). La receta: 3 épocas (20.883 pasos), batches de hasta 160 s de audio con padding, AdamW y learning rate de 5e-5 en el decoder.

## Capacidades

- Transcripción de voz a texto en jemer, incluyendo habla que mezcla jemer con inglés o francés en la misma frase.
- Transcripción en los 14 idiomas originales del modelo base (en, fr, de, es, it, pt, nl, pl, el, vi, ar, ko, ja, zh), con mayor tasa de error que el base.
- Detección automática de idioma: con `language=None` el modelo identifica el idioma, incluido el jemer.
- Manejo de audio largo: los segmentos de más de 35 s se dividen y se recomponen automáticamente.
- Salida con puntuación y mayúsculas (el modelo base fue entrenado con transcripciones puntuadas y con caja).
- Etiquetas de idioma en el chat template (`<|km|>` añadida al template).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Transcripción de medios de comunicación camboyanos: el modelo obtiene un CER de contenido del 16,36% en el corpus de noticias grkpp (348 clips de hasta 30 s), suficiente para generar borradores de subtítulos que un editor humano revisa, con la ventaja de que respeta el jemer nativo en lugar de romanizarlo.
- Atención al cliente en camboyano: permite transcribir llamadas o mensajes de voz de usuarios que alternan jemer e inglés (frecuente en el sector financiero y turístico de Camboya) con un CER del 0,45% en habla mixta, alimentando sistemas de análisis de calidad o de enrutamiento.
- Documentación de ONG y organismos internacionales: entrevistas y testimonios grabados en jemer con terminología en inglés o francés se transcriben en una sola pasada, sin necesidad de cambiar de modelo ni de idioma a mitad de audio.
- Subtitulado y accesibilidad: generación de subtítulos para vídeo en jemer y en los 14 idiomas base, con segmentación automática de audio largo y salida puntuada.
- Investigación lingüística y corpus: creación de transcripciones a gran escala de habla jemer para análisis léxico o entrenamiento de otros sistemas, dado que el modelo produce texto jemer real (un token por carácter) en lugar de aproximaciones fonéticas.
- Evaluación comparativa de ASR multilingüe: sirve como referencia de fine-tuning con rehearsal para estudiar el equilibrio entre añadir una lengua nueva y preservar las existentes, con métricas publicadas por idioma.
- Transcripción de reuniones multilingües: en entornos donde se mezclan inglés, francés y jemer, el modelo mantiene los 14 idiomas base con un CER entre el 1,5% y el 11,7% en FLEURS, adecuado para actas con revisión posterior.

## Benchmarks y rendimiento

CER de contenido (solo letras y marcas; se ignoran espacios, puntuación y mayúsculas), decodificación greedy, datos held-out:

| Conjunto de test | Este modelo (2B) | Modelo base | MMS-1B + adaptador jemer (965M) | PsarAI-ASR-mHuBERT-V2 (95M) |
|---|---:|---:|---:|---:|
| Jemer+inglés / jemer+francés mixto (300 clips) | **0,45%** | – | 1,97% | 1,63% |
| khmer10, jemer leído (10 clips) | **0,65%** | – | 3,88% | 2,37% |
| FLEURS Khmer test (100 clips) | 11,93% | ~100% (sin jemer) | 11,41% | **10,95%** |
| Noticias en jemer, grkpp (348 clips, hasta 30 s) | 16,36% | – | 16,64% | **13,24%** |
| FLEURS English test (100 clips) | 3,32% | **1,27%** | 4,85% | 7,89% |
| FLEURS French test (100 clips) | 1,91% | **0,92%** | 4,78% | 9,05% |

Rendimiento en los 14 idiomas base (FLEURS test, 100 clips por idioma, greedy, idioma indicado, CER de contenido):

| Idioma | Modelo base | Este modelo |
|---|---:|---:|
| Inglés | 1,27% | 3,32% |
| Francés | 0,92% | 1,91% |
| Alemán | 1,06% | 1,62% |
| Español | 0,96% | 1,51% |
| Italiano | 0,75% | 3,09% |
| Portugués | 1,46% | 3,23% |
| Neerlandés | 1,36% | 2,21% |
| Polaco | 0,86% | 2,82% |
| Griego | 2,55% | 5,41% |
| Vietnamita | 1,58% | 4,01% |
| Árabe | 2,00% | 2,37% |
| Coreano | 2,81% | 5,89% |
| Japonés | 2,65% | 6,66% |
| Chino | 6,79% | 11,74% |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (8,7 GB de repositorio, ~4,3 GB de parámetros en bf16) se necesitan aproximadamente 6-8 GB de VRAM contando activaciones y buffers de audio.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante). En GPUs con menos de 8 GB sería necesario cuantizar, opción no documentada por el autor.
- Opciones de despliegue: transformers (requerido, desde la rama main, con `kernels` >=0.19.1,<0.20 o `use_kernels=False`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de audio con arquitectura `cohere_asr_v2`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER jemer (FLEURS) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PsarAI-Transcribe-2B | 2B | 15 (incluye jemer) | 11,93% | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | 2B | 14 (sin jemer) | ~100% (no soporta) | No disponible | Hugging Face |
| MMS-1B + adaptador jemer | 965M | Multilingüe + jemer | 11,41% | No disponible | Hugging Face |
| PsarAI-ASR-mHuBERT-V2 | 95M | Jemer | 10,95% | No disponible | Hugging Face |

La comparativa muestra un compromiso claro: PsarAI-Transcribe-2B es el mejor en habla mixta jemer+inglés/francés (0,45% frente a 1,63-1,97% de las alternativas) y en jemer leído, pero en jemer espontáneo (FLEURS, noticias) los modelos más pequeños especializados (mHuBERT-V2 de 95M y MMS-1B) obtienen CER ligeramente mejores. La ventaja del 2B está en el code-switching y en conservar 14 idiomas adicionales.

## Limitaciones y advertencias

- Degradación en los 14 idiomas base: el error aumenta entre 1,2 y 4 veces respecto al modelo base (la mayoría entre 1,5 y 2,5 veces); italiano y polaco son los más afectados entre las lenguas europeas. Si no se necesita jemer, el modelo base es más preciso.
- Caracteres raros mal transcritos en chino, japonés y coreano: algunos caracteres poco frecuentes salen incorrectamente (el autor cita el ejemplo 章 → 璘).
- En jemer espontáneo el rendimiento es moderado: CER del 11,93% en FLEURS y del 16,36% en noticias, por debajo de modelos especializados más pequeños.
- Riesgo de alucinación: como todo modelo generativo seq2seq, puede producir texto plausible no presente en el audio, especialmente con ruido o acentos no vistos.
- Sesgos de datos: el jemer se entrenó con 165 h de un único dataset (Digital Divide Data) más 36 h de voz sintética de un solo hablante, lo que puede limitar la robustez ante variedades dialectales, hablantes múltiples o ruido ambiental.
- Dependencia de la rama main de transformers y de la versión de `kernels`: la instalación estándar de transformers no incluye `cohere_asr_v2` ni el idioma `km` en la lista de procesado, lo que complica el despliegue reproducible en producción.
- Es un ajuste fino independiente, no oficial de Cohere, sin afiliación ni respaldo de la compañía.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), por lo que el despliegue en GPUs pequeñas o en CPU no está soportado de forma nativa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento subyacentes (CC-BY-SA-4.0 en parte de los datos de jemer y rehearsal).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nphearum/PsarAI-Transcribe-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo alternativo del mismo autor: https://huggingface.co/nphearum/PsarAI-ASR-mHuBERT-V2
