# OEGtech/oeg-pii-ru-lite

## Resumen

OEG PII RU Lite es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección y enmascaramiento de datos personales (PII) en texto en ruso. Lo desarrolla OEG (Open Engineering Group), un equipo que publica este modelo como vista previa (versión 0.1.0) de una familia más amplia de herramientas de anonimización. El problema que resuelve es concreto: identificar datos personales en transcripciones de llamadas telefónicas (donde los números aparecen escritos como palabras y sin puntuación) y en texto de chat desordenado, sustituyéndolos por marcadores reversibles como `[ТЕЛЕФОН_1]`.

Técnicamente es un fine-tune de `redmadrobot-rnd/rubert-base-pii-ner`, un modelo ruBERT-base de 177,8 millones de parámetros con arquitectura transformer encoder y cabeza de clasificación de tokens. El autor amplió el clasificador de 43 a 57 etiquetas para cubrir 28 tipos de entidad (nombres, direcciones, contactos, documentos, datos bancarios y nicks de mensajería). El modelo es relevante ahora porque aborda un caso de uso poco cubierto: la pseudonimización de PII en ruso sobre texto procedente de ASR (reconocimiento automático del habla), un escenario donde los modelos genéricos de NER rinden mal.

La licencia es Apache 2.0, igual que el modelo base, y el repositorio ocupa 0,7 GB con pesos en safetensors. Se distribuye con un script auxiliar (`oeg_pii_mask.py`) que gestiona la segmentación por palabras y la sustitución reversible, ya que el pipeline estándar de `transformers` con agregación de sub-tokens da resultados menos precisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, ruBERT-base) con cabeza de clasificación de tokens |
| Parametros totales | 177.760.569 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es ruBERT-base; la model card no especifica el máximo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `redmadrobot-rnd/rubert-base-pii-ner`, un ruBERT-base de 178M de parámetros. El clasificador se extendió de 43 a 57 etiquetas, conservando los pesos de las etiquetas originales e incorporando 7 tipos nuevos (DATE_OF_BIRTH, TG_NICK, MAX_NICK, BANK_ACCOUNT, CORR_ACCOUNT, BIK, KPP). La tarea es token-classification con etiquetado a nivel de palabra completa: el script `oeg_pii_mask.py` segmenta el texto en palabras antes de la inferencia, porque la agregación estándar de sub-tokens del pipeline reduce la precisión.

El conjunto de entrenamiento tiene 173.193 filas, un tercio de ellas sin datos personales. Se compone de `redmadrobot-rnd/pii_train` (MIT), con números de documento regenerados en el mismo formato y algunos nombres transliterados a latín, y un fragmento de `Den4ikAI/russian_dialogues` (MIT) de unas 106.000 líneas cortas de chats públicos de Telegram, filtradas por reglas y un modelo para eliminar líneas con dígitos, enlaces, nombres o menciones a datos personales. Todos los datos personales son ficticios, generados con Faker y generadores de formato. Se generaron variantes de texto: normal, sin puntuación, y llamada simulada (números como palabras, muletillas, palabras omitidas y erratas).

El entrenamiento usó 4 épocas, lr 2e-5 con decaimiento lineal, batch 32, bf16 y peso de clase O de 0.5; se eligió la época 3 por F1 en un conjunto de validación. Se entrenó en un único portátil con GPU NVIDIA RTX Spark N1X. El conjunto `pii_benchmark` no se usó ni en entrenamiento ni en selección del modelo.

## Capacidades

- Detección de 28 tipos de entidad: nombres (FIRST_NAME, LAST_NAME, MIDDLE_NAME, DATE_OF_BIRTH), direcciones (COUNTRY, REGION, DISTRICT, CITY, STREET, HOUSE), contactos (PHONE, EMAIL, URL, IP_ADDRESS, TG_NICK, MAX_NICK), documentos (PASSPORT, INN, SNILS, OMS, DRIVER_LICENSE, MILITARY_ID, BIRTH_CERTIFICATE, CREDIT_CARD) y datos bancarios (BANK_ACCOUNT, CORR_ACCOUNT, BIK, KPP).
- Enmascaramiento reversible mediante marcadores en ruso (`[ТЕЛЕФОН_1]`, `[ИМЯ_1]`, etc.) con un mapa de restauración que conserva los valores reales.
- Robustez específica ante texto sin puntuación, en minúsculas y con números escritos como palabras (escenario de transcripción de llamadas).
- Procesamiento de texto de chat desordenado procedente de Telegram y del mensajero MAX.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado de tokens, no generativo.
- Capacidad monolingüe: solo ruso.

## Casos de uso

- Enmascaramiento de transcripciones de centros de llamadas: el modelo detecta teléfonos, nombres y documentos en texto ASR donde los números aparecen como palabras ("восемь девятьсот..."), sustituyéndolos por marcadores antes de almacenar o analizar la transcripción. Es su escenario principal y donde muestra la mayor mejora frente al modelo base (95,79% de entidades encontradas frente a 42,41%).
- Pseudonimización de logs de chat de soporte: en conversaciones de Telegram o MAX, permite reemplazar nicks, correos y teléfonos por marcadores reversibles, manteniendo la estructura del diálogo para análisis posterior.
- Preprocesado para pipelines de analítica: antes de enviar texto ruso a un sistema de BI o a un modelo de lenguaje, el modelo elimina PII y reduce el riesgo de exposición de datos en herramientas de terceros.
- Cumplimiento de protección de datos en flujos internos: como capa de detección previa a revisiones humanas, marca los fragmentos que requieren revisión manual antes de exportar datos fuera del perímetro de la organización.
- Anonimización de datasets de investigación: para publicar corpus de diálogos rusos con los identificadores personales sustituidos de forma reversible, conservando la posibilidad de reidentificar en entornos controlados.
- Detección de datos bancarios en comunicaciones: identifica cuentas, BIK y KPP en correos o mensajes, útil para alertar sobre filtración de datos financieros en canales no seguros.
- Enmascaramiento en herramientas de dictado o voz a texto: integrado tras un motor ASR, limpia la salida antes de mostrarla o guardarla.

## Benchmarks y rendimiento

Métricas por palabra. "Encontrado" es la proporción de entidades reales tocadas por al menos una etiqueta de cualquier tipo; "precisión" es la proporción de etiquetas que caen sobre una entidad real. Ninguno de estos conjuntos se usó para entrenamiento ni selección del modelo.

| Test | Modelo base: encontrado / precisión | OEG PII RU Lite: encontrado / precisión |
|---|---|---|
| pii_benchmark, texto normal (5.614 entidades) | 95,46% / 98,48% | 96,96% / 96,09% |
| pii_benchmark, sin puntuación, minúsculas | 83,29% / 98,41% | 95,06% / 96,01% |
| pii_benchmark, llamada simulada (números como palabras) | 42,41% / 98,57% | 95,79% / 92,20% |
| Test manual de OEG (102 entidades, 108 líneas) | 54,37% / 94,92% | 88,24% / 96,77% |

Solo con valores nunca vistos en entrenamiento: en llamadas simuladas el modelo encuentra el 94,85% (modelo base 36,35%); en texto normal, el 96,78% (modelo base 93,58%). El protocolo de puntuación difiere del de la model card del modelo base, por lo que los números de ambas fichas no son comparables directamente; la tabla puntúa ambos modelos con el mismo criterio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 177,8M de parámetros. En fp32 ocupa unos 0,7 GB; en fp16/bf16, unos 0,35 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve. Una RTX 3060, RTX 4060 o superior es más que suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM, incluidas GTX 1650 o RTX 3050.
- Opciones de despliegue: `transformers` con PyTorch (vía documentada), el script `oeg_pii_mask.py` del repositorio, y potencialmente vLLM o TGI para serving por lotes (no documentado por el autor). No se ofrecen pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder BERT-base, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.
- Entrenamiento: se realizó en una NVIDIA RTX Spark N1X, lo que indica que el fine-tune es viable en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| OEG PII RU Lite | 177,8M | No disponible | Ruso | Apache 2.0 | NER de PII en ruso, texto ASR y chat |
| redmadrobot-rnd/rubert-base-pii-ner (base) | ~178M | No disponible | Ruso | Apache 2.0 | NER de PII en ruso, texto normal |
| Modelos NER multilingües genéricos (p. ej. XLM-R base) | ~278M | 512 tokens | Multilingüe | MIT / Apache 2.0 según variante | NER general, no especializado en PII ruso ni en texto ASR |

La comparación directa más relevante es con su modelo base: OEG PII RU Lite mejora sustancialmente en texto sin puntuación (95,06% frente a 83,29%) y en llamadas simuladas (95,79% frente a 42,41%), a costa de más falsos positivos en texto normal (etiquetas extra en 56 de 371 frases sin datos personales, frente a 13 del base). No se dispone de datos de benchmarks frente a modelos NER multilingües genéricos en la información proporcionada.

## Limitaciones y advertencias

- Los datos bancarios con indicadores en mayúsculas ("БИК 044525225", "КПП 231001001", "к/сч") se pierden en gran medida en el test manual: KPP y cuenta corresponsal, 0 de 2; BIK, 2 de 4. Las variantes en minúsculas ("бик", "кпп", "р/с") funcionan mejor. Pendiente de corregir en la 0.2.0.
- Los nicks sin indicador explícito ("ник vadim_prokat") y el año de nacimiento ("1994 г.р.") se pierden con frecuencia.
- Más falsos positivos que el modelo base: en texto normal aparecieron etiquetas extra en 56 de 371 frases sin datos personales (13 en el modelo base).
- Las llamadas son simuladas: el texto se reescribió programáticamente (números como palabras, sin puntuación, muletillas). No se ha medido la calidad sobre transcripciones reales con errores de reconocimiento de voz.
- Los nombres extranjeros en texto en inglés y las abreviaturas ("СПБ") se pierden más que otros tipos.
- El test manual lo escribió el propio equipo y es pequeño; no hay anotación independiente.
- El modelo es una capa de protección: no garantiza la anonimización completa ni el cumplimiento por sí solo de la ley rusa 152-FZ ni de ninguna otra. La sustitución reversible es pseudonimización, y esos datos pueden seguir contando como datos personales.
- Es una versión preview (0.1.0); el autor advierte de que se deben leer las limitaciones antes de usarla.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets subyacentes tienen sus propias condiciones (MIT en los datasets de Red Mad Robot y Den4ikAI); conviene revisarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OEGtech/oeg-pii-ru-lite
- Modelo base: https://huggingface.co/redmadrobot-rnd/rubert-base-pii-ner
- Repositorio de código (entrenamiento, evaluación y enmascaramiento): https://github.com/Open-Engineering-Group/oeg-pii-ru
- Dataset de entrenamiento: https://huggingface.co/datasets/redmadrobot-rnd/pii_train
- Dataset de benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- Dataset de diálogos: https://huggingface.co/datasets/Den4ikAI/russian_dialogues
- Web del autor: https://oegtech.ru
