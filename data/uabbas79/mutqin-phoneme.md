# uabbas79/mutqin-phoneme

## Resumen

Mutqin (مُتقِن) es un modelo de reconocimiento fonético del Corán desarrollado por el usuario uabbas79. Se trata de un fine-tune de `facebook/wav2vec2-xls-r-1b` con una cabeza CTC que transcribe recitaciones coránicas (tradición Hafs 'an 'Asim) a una secuencia de 43 símbolos fonéticos, incluyendo vocales cortas, longitud vocálica y sukun, sin necesidad de conocer previamente el versículo (ayah). Dado el texto del ayah, también puede señalar la palabra recitada de forma distinta a cualquier lectura legal.

El modelo se publica como una versión de investigación (v0.4.2) y forma parte de un sistema de detección de errores de recitación (tajweed). La versión actual combina varios modelos: el modelo principal Mutqin (fp32, 3,9 GB), un modelo telefónico Mutqin (`phone/`) y `uabbas79/quran-phoneme-w2v-bert` v4.2.2 (`phone_v422/`, w2v-BERT 2.0 de 606M), con enrutamiento automático según el ancho de banda del audio. El repositorio completo ocupa 14,0 GB y suma 967,47 millones de parámetros en el modelo principal.

Es relevante ahora porque aborda un problema de nicho con métricas concretas: la detección automática de errores de recitación en audio de estudio y de teléfono, con tasas de error fonético (PER) declaradas por el autor del 0,54 % en el test de estudio y del 1,88 % en el test telefónico. La licencia Apache-2.0 y su compatibilidad con `transformers` y endpoints facilitan su integración en aplicaciones educativas y de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder wav2vec2-XLS-R (48 capas, anchura 1280) con cabeza CTC convolucional estriada |
| Parametros totales | 967.470.251 (encoder + cabeza CTC) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana no declarada) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | arabe (recitacion coranica, Hafs 'an 'Asim) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 3,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-1b`, un encoder Transformer de 48 capas y anchura 1280 preentrenado de forma autosupervisada sobre audio multilingüe. Sobre él se añade una cabeza CTC que transforma los frames del encoder (20 ms) mediante convolución estriada a frames de 40 ms, seguida de GELU, LayerNorm, dropout de 0,1 y una capa lineal de 43 salidas. La entrada es audio mono a 16 kHz normalizado por clip (media cero, varianza unitaria); la salida es un símbolo fonético cada 40 ms, con el token blank mapeado a `[PAD]` (índice 0). Las vocales largas aparecen como una letra madd repetida.

El entrenamiento se realizó sobre los conjuntos `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`, usando el vocabulario de 43 símbolos de `obadx/muaalem-model-v3_2`. No se detalla en la información disponible el número de tokens de audio ni si hubo etapas de RLHF o DPO (poco habituales en ASR CTC). La innovación destacable es el sistema de enrutamiento por ancho de banda: si `log10(E por encima de 4 kHz / E 0,1–4 kHz) < -3.47`, el audio se considera telefónico y se puntúa con un ensemble de dos modelos; en caso contrario, se usa el modelo de estudio.

## Capacidades

- Transcripción fonética de recitación coránica en 43 símbolos, con vocales cortas, longitud vocálica y sukun.
- Detección de errores de recitación: dado el texto del ayah, señala la palabra recitada de forma distinta a todas sus lecturas legales.
- Puntuación de candidatos mediante log-verosimilitud diferencial (decodificado frente a la mejor lectura legal), manteniendo fijas las palabras vecinas.
- Enrutamiento automático entre audio de estudio y audio telefónico (banda limitada).
- Ensemble de dos modelos fonéticos para audio telefónico, con umbral unificado de 0,06 sobre las puntuaciones centradas.
- Salida en dos formatos: cadena de símbolos propia (`phonemes`) y tokens del Quran Tajweed Benchmark (`tj3`), con eliminación de reinicios del recitador.
- No soporta tool calling, agentes ni multimodalidad; es un modelo puramente de ASR fonético.

## Casos de uso

- Verificación de recitación en aplicaciones educativas: el modelo transcribe los fonemas recitados y, comparándolos con el texto del ayah, puede señalar la palabra errónea, lo que permite dar retroalimentación automática a estudiantes de tajweed.
- Corrección de recitación por teléfono: gracias al enrutamiento por ancho de banda y al ensemble telefónico, puede evaluar grabaciones de baja calidad (llamadas, audios comprimidos) con una tasa de falsos positivos declarada del 7,9 % en el test telefónico.
- Evaluación automática de concursos de recitación: el pipeline de veredictos por palabra permite puntuar recitaciones de estudio con un board score declarado de 77,35 y un Tajweed Value de 48,86.
- Investigación en fonética árabe: la salida de 43 símbolos con resolución de 40 ms sirve para estudios de duración vocálica, madd y sukun en corpus coránicos.
- Generación de corpus anotados: el modelo puede transcribir grandes volúmenes de audio de `fawazahmed0/quran-audio` para crear alineaciones fonéticas a nivel de frame.
- Integración en pipelines de control de calidad: mediante `inference.py` y el scorer del benchmark, se puede automatizar la revisión de grabaciones antes de su publicación.
- Detección de reinicios y errores de fluidez: la eliminación de reinicios del recitador en la salida `tj3` facilita el análisis de pausas y repeticiones.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Quran Tajweed Benchmark, correct_t1p_test | Phoneme error rate (PER) | 0,54 % |
| Test telefonico (simulacion de llamada) | PER | 1,88 % |
| Test telefonico | Board score | 71,16 |
| Test telefonico | Recitaciones correctas marcadas erróneamente | 7,9 % |
| Simulacion telefonica no vista | Board score | 70,33 |
| Test de estudio | Board score | 77,35 |
| Test de estudio | Tajweed Value | 48,86 |
| QuranMB test | PER | 12,28 % |

El autor compara con sus propias versiones anteriores: v0.3 obtenía board score 67,84 en el test telefónico y 16,4 % de falsos positivos; v4.2.2 obtenía 69,41 y 11,2 % respectivamente. No se aportan comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: el modelo principal en fp32 (3,9 GB) requiere al menos unos 8 GB de VRAM para inferencia con overhead; el ensemble completo (tres modelos, 10,2 GB en disco) necesita aproximadamente 12–16 GB si se cargan todos simultáneamente.
- GPU recomendadas: A100, H100 o RTX 4090 para el ensemble completo; RTX 3090 o RTX 4080 también son suficientes para el modelo principal.
- Cabe en GPU de consumo: sí, el modelo principal en fp32 cabe en GPUs de 8 GB o más; el ensemble completo requiere 16 GB o más.
- Opciones de despliegue: `transformers` (>= 4.46), `torch`, `torchaudio`, `soundfile` y `huggingface_hub` mediante `inference.py`; compatible con endpoints. No se declara soporte explícito de vLLM, llama.cpp, Ollama ni TGI (CTC sobre audio no es el caso típico de estos motores).
- Latencia y throughput: no disponibles. El autor indica que cada grabación pasa por dos modelos, aproximadamente el doble de tiempo que v0.4.1 en audio de estudio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uabbas79/mutqin-phoneme v0.4.2 | 967M | no disponible | 0,54 % (estudio) | Apache-2.0 | Hugging Face |
| uabbas79/quran-phoneme-w2v-bert v4.2.2 | 606M | no disponible | no disponible | MIT | Hugging Face |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| facebook/wav2vec2-xls-r-1b | 1B | no disponible | no aplica (preentrenamiento) | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos citados en la información disponible; no se han publicado métricas cruzadas con alternativas de terceros.

## Limitaciones y advertencias

- Es una versión de investigación (research release); no se garantiza estabilidad de API ni de resultados entre versiones.
- El modelo está especializado exclusivamente en recitación coránica en la tradición Hafs 'an 'Asim; no es un ASR general en árabe.
- La detección de errores depende del texto del ayah y del pipeline de veredictos; sin el manifiesto y el scorer del benchmark no se obtienen veredictos por palabra.
- Riesgo de falsos positivos: el 7,9 % de recitaciones correctas se marcan erróneamente en el test telefónico (4,4 % en estudio según v4.2.2).
- El ensemble completo requiere descargar unos 10,2 GB y ejecutar dos modelos por grabación, lo que duplica el coste computacional.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos específicos ni limitaciones de contexto o idioma más allá de la especialización coránica.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/mutqin-phoneme
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Modelo ensemble telefónico: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Vocabulario de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset de anotación: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset Tarteel: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset de audio coránico: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Benchmark de tajweed: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
