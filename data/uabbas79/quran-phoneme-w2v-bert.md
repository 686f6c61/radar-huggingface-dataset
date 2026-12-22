# uabbas79/quran-phoneme-w2v-bert

## Resumen

`uabbas79/quran-phoneme-w2v-bert` es un modelo de reconocimiento automático del habla especializado en fonemas de recitación del Corán (lectura Hafs 'an 'Asim), desarrollado por el usuario uabbas79 y publicado en Hugging Face. Se trata de un fine-tuning de `facebook/w2v-bert-2.0` con arquitectura `Wav2Vec2BertForCTC` y 606 millones de parámetros, que transcribe audio a una secuencia de 43 símbolos fonéticos (incluyendo vocales cortas, longitud vocálica y sukun) sin necesidad de conocer previamente el versículo.

Su relevancia radica en que no es un modelo ASR genérico: está entrenado para detectar errores de tajweed, es decir, desviaciones respecto a las lecturas legales del Corán. Además de transcribir, señala palabras recitadas de forma incorrecta, y desde la versión v4.3.2 es capaz de localizar el ayah a partir del propio audio (sobre los 6.236 ayat del Corán) y verificar la recitación contra ese texto de referencia. El modelo se distribuye con licencia MIT, lo que facilita su uso comercial y su integración en aplicaciones de aprendizaje y corrección de recitación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Wav2Vec2BertForCTC` (transformer con CTC) |
| Parámetros totales | 605.722.475 (~606M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono; un frame de salida cada 40 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 12,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0` y se ajusta con una cabeza CTC (`Wav2Vec2BertForCTC`). La entrada es audio mono a 16 kHz y la salida es una secuencia de 43 símbolos fonéticos heredados del vocabulario de `obadx/muaalem-model-v3_2` (`vocab.json`, con `[PAD]` como blank en la posición 0). Las vocales largas se representan como repetición de la letra madd (por ejemplo, `َاا`). El modelo produce un frame de salida cada 40 ms.

El entrenamiento se realizó en tres fases incrementales documentadas en la model card: la etapa 1 (v1) con recitación de estudio; la etapa 2 (v2) con grabaciones de aplicación del dataset `tarteel-ai/tlog`; y la etapa 3 (v4) añadiendo más recitadores de `fawazahmed0/quran-audio`, entrenamiento para audio con ancho de banda limitado y una nueva normalización de características. También se usó `obadx/muaalem-annotated-v3`. No se indica el número total de tokens ni si hubo RLHF o DPO.

Como innovaciones destacables, la versión v4.3 incorpora dos modelos adicionales (`add_h1c/` y `add_h2p/`) con la misma arquitectura para añadir banderas de vocal o longitud vocálica en la ruta de benchmark; y la v4.2.1 añade un clasificador opcional de qalqala sobre la consonante dal (regresión logística sobre los estados de la capa 20). El script `inference.py` incluye eliminación de reinicios del recitador (repetición de pasajes) y, desde v4.3.2, verificación contra el ayah localizado en `quran_lattice.json.gz`.

## Capacidades

- Transcripción fonética de recitación coránica en árabe (lectura Hafs 'an 'Asim) a 43 símbolos fonéticos.
- Detección de errores de tajweed: señala palabras recitadas de forma distinta a cualquier lectura legal.
- Localización automática del ayah a partir del audio (v4.3.2), sobre los 6.236 ayat.
- Verificación contra el texto de referencia cuando se proporciona el ayah (`--manifest`).
- Eliminación de reinicios del recitador (repeticiones parciales de un pasaje).
- Modo de transcripción libre (`--free`) sin texto de referencia.
- Detección opcional de qalqala en dal (`--qalqala`).
- Salida en tokens fonéticos del formato del Quran Tajweed Benchmark (`tj3`).
- No soporta tool calling, agentes, visión ni audio fuera del dominio de recitación coránica.

## Casos de uso

- Corrección de recitación en aplicaciones de aprendizaje: el modelo transcribe la recitación del usuario y señala las palabras con desviaciones respecto a la lectura legal, permitiendo feedback automático en tiempo real sin que el usuario indique el versículo.
- Localización de versículos por audio: dado un fragmento de recitación, el modelo identifica el ayah correspondiente entre los 6.236 ayat, útil para aplicaciones de búsqueda o navegación por audio.
- Control de calidad en plataformas de audio coránico: verificación automática de grabaciones antes de su publicación, detectando errores de tajweed o palabras mal recitadas.
- Evaluación de recitadores y estudiantes: generación de informes objetivos sobre precisión fonética y cumplimiento de reglas de tajweed a partir de grabaciones.
- Investigación en fonética árabe y tajweed: obtención de transcripciones fonéticas alineadas con un vocabulario estandarizado de 43 símbolos, útil para análisis lingüístico.
- Integración en pipelines de anotación de datasets: transcripción y etiquetado automático de grandes volúmenes de audio coránico procedentes de distintos recitadores.
- Detección de qalqala: con el clasificador opcional, identificar si el recitador omitió o realizó débilmente la qalqala en la consonante dal.

## Benchmarks y rendimiento

La model card publica tasas de error fonético (PER) y porcentaje de recitaciones marcadas erróneamente (umbral 0,3) por versión:

| Versión | Cambio principal | Test PER | Recitaciones marcadas erróneamente (thr 0,3) |
|---|---|---|---|
| v4.3.2 (actual) | Verificación contra ayah localizado en audio | 0,54 % | 1,24 % |
| v4.3.1 | Ajuste de umbrales y puerta de grabación | 0,54 % | 1,24 % |
| v4.3 | Dos modelos add-on para banderas | 0,54 % | 1,24 % |
| v4.2.2 | Qalqala retrenado | 0,54 % | 1,24 % |
| v4.2.1 | Qalqala opcional en dal | 0,54 % | 1,24 % |
| v4.2 | Corrección de eliminación de reinicios | 0,54 % | 1,24 % |
| v4.1 | Máximo una palabra marcada por recitación | 0,61 % | 1,57 % |
| v4 | Etapa 3 de entrenamiento | 0,61 % | 1,57 % |
| v3 | Corrección de veredicto de palabra | 1,22 % | 2,25 % |
| v2 | Etapa 2 (grabaciones de app) | 1,22 % | 2,19 % |
| v1 | Etapa 1 (solo estudio) | 1,44 % | 2,58 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por no tratarse de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 606M parámetros en precisión completa (fp32) serían aproximadamente 2,4 GB de pesos; en fp16/bf16, alrededor de 1,2 GB, más el overhead de activaciones y audio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible explícitamente, pero por tamaño de parámetros el modelo es manejable en GPU de consumo con suficiente VRAM.
- Opciones de despliegue: la model card documenta el uso mediante `transformers` (>=4.46), `torch`, `torchaudio`, `soundfile`, `numpy` y `huggingface_hub`, con el script `inference.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `uabbas79/quran-phoneme-w2v-bert` | 606M | no disponible (audio 16 kHz, frame cada 40 ms) | PER 0,54 % (v4.3.2) | MIT | Hugging Face |
| `obadx/muaalem-model-v3_2` | no disponible | no disponible | no disponible | no disponible | Hugging Face (referencia del vocabulario) |
| `facebook/w2v-bert-2.0` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está restringido a la lectura Hafs 'an 'Asim del Corán; no es un ASR generalista para árabe.
- La model card advierte que el modelo transcribe qalqala casi siempre que un dal la requiere, aunque el recitador no la haya realizado; por ello la transcripción por sí sola no puede mostrar una qalqala omitida y se necesita el clasificador opcional.
- Riesgo de alucinación en la localización del ayah: la propia model card indica que, cuando la coincidencia no es segura, `tj3` recurre a la transcripción simple.
- El modelo requiere su propio `inference.py` por versión (la normalización de características cambió en v4); usar el script de otra versión puede dar resultados incorrectos.
- Los modelos add-on (`add_h1c/`, `add_h2p/`) solo se usan en la ruta de benchmark (`--manifest`); la transcripción simple carga un único modelo.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia MIT.
- No se dispone de información sobre cuantizaciones, latencia ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Vocabulario de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset `obadx/muaalem-annotated-v3`: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset `tarteel-ai/tlog`: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset `fawazahmed0/quran-audio`: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Quran Tajweed Benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
