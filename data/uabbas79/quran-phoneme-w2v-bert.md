# uabbas79/quran-phoneme-w2v-bert

## Resumen

`uabbas79/quran-phoneme-w2v-bert` es un modelo de reconocimiento automático de voz especializado en fonemas de recitación coránica (Hafs 'an 'Asim), desarrollado por el usuario uabbas79. Se trata de un fine-tune de `facebook/w2v-bert-2.0` con arquitectura `Wav2Vec2BertForCTC` (606 millones de parámetros) que transcribe el audio de una recitación a una secuencia de 43 símbolos fonéticos, incluyendo vocales cortas, longitud vocálica y sukun, sin necesitar el texto del ayah como entrada.

El modelo resuelve dos problemas concretos: la transcripción fonética de la recitación y la detección de errores de tajweed cuando se proporciona el texto de referencia del ayah. Su relevancia radica en que la versión actual (v4.3.1) alcanza un error de tasa de fonemas (PER) del 0,54 % en el conjunto de prueba y solo marca erróneamente el 1,24 % de las recitaciones correctas con un umbral de 0,3, tras varias iteraciones de entrenamiento con datos de estudio, grabaciones de aplicaciones y audio de múltiples recitadores.

El modelo está disponible en Hugging Face con licencia MIT, soporte para `transformers`, y un script de inferencia propio (`inference.py`) que gestiona la decodificación greedy, la eliminación de reinicios del recitador y comprobaciones opcionales de qalqala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (transformer con CTC) |
| Parametros totales | 605.722.475 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; un frame de salida cada 40 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe, recitación coránica) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 12,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en `Wav2Vec2BertForCTC`, un transformer con cabeza de Connectionist Temporal Classification (CTC) que procesa audio mono a 16 kHz y emite un frame de salida cada 40 ms. El vocabulario de salida son los 43 símbolos fonéticos de `obadx/muaalem-model-v3_2`, con el token blank `[PAD]` indexado en 0. Las vocales largas se representan como letras madd repetidas (por ejemplo, `َاا`).

El entrenamiento se realizó en tres etapas incrementales: la etapa 1 (v1) usó solo recitación de estudio; la etapa 2 (v2) continuó con grabaciones de aplicaciones del dataset `tarteel-ai/tlog`; la etapa 3 (v4) añadió más recitadores de `fawazahmed0/quran-audio`, entrenamiento para audio de banda limitada y una nueva normalización de características. Los datasets empleados incluyen `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`. Las versiones posteriores (v4.1 a v4.3.1) son principalmente cambios en `inference.py` y modelos add-on (`add_h1c/`, `add_h2p/`) para banderas de vocal y longitud, además de un clasificador opcional de qalqala sobre dal entrenado con 192 hablantes y probado con 96 hablantes distintos (AUC de 0,886 en v4.2.2).

## Capacidades

- Transcripción fonética de recitación coránica (Hafs 'an 'Asim) a 43 símbolos, incluyendo vocales cortas, longitud vocálica y sukun.
- Detección de errores de tajweed cuando se proporciona el texto del ayah mediante `--manifest`, señalando palabras recitadas de forma distinta a cualquier lectura legal.
- Eliminación de reinicios del recitador: cuando un pasaje de al menos 6 fonemas se repite inmediatamente, se conserva la primera lectura y se descarta la repetición.
- Comprobación opcional de qalqala en dal (`--qalqala`) mediante un clasificador logístico sobre los estados de la capa 20, que estima la probabilidad de qalqala ausente o débil.
- Modelos add-on (`add_h1c/`, `add_h2p/`) que añaden una bandera de vocal o longitud cuando la versión base no marca ninguna palabra.
- Salida en dos formatos: cadena de símbolos propia (`phonemes`) y tokens fonéticos del Quran Tajweed Benchmark (`tj3`).
- Soporte de `transformers` (>= 4.46) y script de inferencia con decodificación greedy.

## Casos de uso

- **Evaluación automática de recitación en aplicaciones educativas**: el modelo transcribe la recitación del estudiante a fonemas y, con el texto del ayah (`--manifest`), identifica palabras recitadas incorrectamente, permitiendo feedback inmediato sin intervención humana.
- **Detección de errores de tajweed en plataformas de aprendizaje**: la comprobación de qalqala en dal (`--qalqala`) permite señalar sitios donde el estudiante omitió o debilitó la qalqala, con una AUC de 0,886 en hablantes no vistos.
- **Verificación de calidad de grabaciones coránicas**: el modelo puede procesar lotes de recitaciones para detectar desviaciones respecto a la lectura legal, útil en producción de audio coránico.
- **Indexación y búsqueda fonética de recitaciones**: la transcripción a 43 símbolos permite buscar pasajes por sonido en lugar de por texto, facilitando la localización de versículos en archivos de audio.
- **Análisis de reinicios y repeticiones del recitador**: la lógica de eliminación de reinicios en `tj3` permite obtener una transcripción limpia de la recitación, útil para alinear audio con texto.
- **Investigación en fonética árabe y tajweed**: el modelo proporciona una representación fonética estandarizada (43 símbolos) que puede usarse como base para estudios comparativos entre recitadores o entre lecturas.
- **Integración en pipelines de evaluación de recitadores**: con `inference.py` y la salida JSON (`audio`, `phonemes`, `tj3`), el modelo se integra en flujos automatizados de evaluación de recitaciones.

## Benchmarks y rendimiento

| Version | Test PER | Recitaciones marcadas erróneamente (umbral 0,3) |
|---|---|---|
| v4.3.1 (actual) | 0,54 % | 1,24 % |
| v4.3 | 0,54 % | 1,24 % |
| v4.2.2 | 0,54 % | 1,24 % |
| v4.2.1 | 0,54 % | 1,24 % |
| v4.2 | 0,54 % | 1,24 % |
| v4.1 | 0,61 % | 1,57 % |
| v4 | 0,61 % | 1,57 % |
| v3 | 1,22 % | 2,25 % |
| v2 | 1,22 % | 2,19 % |
| v1 | 1,44 % | 2,58 % |

Comprobación de qalqala en dal (hablantes de Surat al-Ikhlas, separados por hablante):

| Métrica | Modelo (v4.2) | Qalqala check v4.2.1 | Qalqala check v4.2.2 |
|---|---|---|---|
| Separación de qalqala ausente/débil vs correcta (AUC) | 0,72 | 0,868 | 0,886 |
| Igual, con silencio/ruido añadido antes y después y luego recortado (media de 3 configuraciones) | — | 0,869 | 0,886 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 606 millones de parámetros, la inferencia en precisión completa requeriría aproximadamente 2,4 GB de pesos, pero no se especifica en la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (>= 4.46) con `torch`, `torchaudio`, `soundfile`, `numpy` y `huggingface_hub`; el autor proporciona `inference.py` para decodificación greedy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uabbas79/quran-phoneme-w2v-bert | 605.722.475 | no disponible | PER 0,54 % (v4.3.1) | MIT | Hugging Face |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (proporciona el vocabulario de 43 símbolos) |
| facebook/w2v-bert-2.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos comparativos de rendimiento con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en recitación coránica (Hafs 'an 'Asim) en árabe; no es un modelo de ASR general.
- El modelo transcribe qalqala casi siempre que un dal la requiere, independientemente de si el recitador la realizó; por ello la transcripción no puede mostrar una qalqala ausente y se requiere el clasificador opcional (`--qalqala`) para detectarlo.
- La detección de errores de tajweed requiere proporcionar el texto del ayah (`--manifest`); sin él, el modelo solo transcribe fonemas y no puede señalar desviaciones respecto a la lectura legal.
- La comprobación de qalqala se entrenó y probó con grabaciones de Surat al-Ikhlas de aprendices (192 hablantes de entrenamiento, 96 de prueba); su generalización a otras suras o a recitadores expertos no está documentada.
- Los modelos add-on (`add_h1c/`, `add_h2p/`) solo se usan en la ruta de benchmark con `--manifest`; la transcripción simple carga un solo modelo.
- Cada versión requiere su propio `inference.py`; en particular, v4 necesita su script debido al cambio en la normalización de características.
- No se dispone de información sobre sesgos, riesgo de alucinación en otros dominios, ni sobre el rendimiento con audio de baja calidad o ruido intenso más allá de lo indicado en la model card.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Vocabulario de fonemas (muaalem-model-v3_2): https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset obadx/muaalem-annotated-v3: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset tarteel-ai/tlog: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset fawazahmed0/quran-audio: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Quran Tajweed Benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
