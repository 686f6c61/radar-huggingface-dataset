# ValantisAndreas/heva-baselines

## Resumen

HEVA baselines es un conjunto de encoderes multilingues ajustados (fine-tuned) para la extraccion de valores patrimoniales y culturales a partir de texto. Lo desarrolla ValantisAndreas dentro del proyecto *HEVA: A Dataset, Toolkit and Benchmark for Heritage Value Extraction*, cuyo codigo, datos y resultados completos estan en el repositorio de GitHub del proyecto. El modelo parte de dos backbones conocidos, `bert-base-multilingual-cased` (mBERT) y `FacebookAI/xlm-roberta-base` (XLM-R base), y resuelve dos tareas concretas: clasificacion multietiqueta de valores culturales (T1) y extraccion de tramos de texto que expresan esos valores (T2, etiquetado BIO con 17 etiquetas).

El marco de valores utilizado es el Cultural Value Framework, con ocho valores: social, economico, politico, historico, estetico, cientifico, de antiguedad (age) y ecologico. Para cada tarea y cada encoder se publican tres semillas de entrenamiento (seed13, seed14 y seed15), lo que permite medir la varianza de los resultados. La relevancia practica es acotada pero clara: no es un modelo generativo, sino una familia de clasificadores de referencia (baselines) para tareas de analisis de patrimonio cultural en ingles, neerlandes y chino.

El repositorio ocupa 13,1 GB porque agrupa doce subcarpetas de modelo (4 combinaciones de tarea y encoder multiplicadas por 3 semillas), lo que obliga a descargar solo la subcarpeta concreta que se necesite mediante el parametro `subfolder`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders transformer tipo BERT / RoBERTa (mBERT y XLM-R base) con cabeceras de clasificacion de secuencia (T1) y de token (T2) |
| Parametros totales | No disponible de forma explicita; corresponde a los tamanos de los backbones (mBERT ~178 M y XLM-R base ~278 M) mas cabeceras |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 subwords (longitud maxima de entrada en entrenamiento) |
| Tipos de cuantizacion | No disponible; pesos en precision completa (safetensors) |
| Idiomas soportados | Ingles (en), neerlandes (nl), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelos base | `google-bert/bert-base-multilingual-cased`, `FacebookAI/xlm-roberta-base` |
| Tareas | T1: clasificacion multietiqueta (8 valores); T2: etiquetado BIO (17 etiquetas) |
| Semillas publicadas | seed13, seed14, seed15 por tarea y encoder |
| Tamano del repositorio | 13,1 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Se trata de dos encoderes transformer estandar entrenados por separado para cada una de las dos tareas. En T1 se usa una cabecera de clasificacion multietiqueta con activacion sigmoide y umbral de 0,5: un texto puede expresar varios valores simultaneamente. En T2 se usa una cabecera de etiquetado de tokens con esquema BIO (una etiqueta `O` y `B-`/`I-` para cada uno de los ocho valores); la prediccion de cada palabra se toma del primer subword que la representa.

El entrenamiento parte de la particion publicada por el proyecto: division 70/10/20 en train, validacion y test mediante estratificacion iterativa (semilla de particion 13). Se optimiza con AdamW, learning rate 2e-5, weight decay 0,01, un 10 % de warm-up y batch size 8 sobre entradas de hasta 512 subwords. T1 entrena como maximo 20 epocas con parada temprana tras tres epocas sin mejora en micro-F1 de validacion; T2 entrena como maximo 50 epocas con parada tras cinco sin mejora en F1 exacto de tramos. La epoca final se elige por la mejor metrica de validacion.

El desequilibrio de etiquetas se aborda con pesos en la funcion de perdida: en T1 cada valor positivo se pondera por el ratio de ejemplos negativos frente a positivos en train, y en T2 cada etiqueta se pondera por la inversa de su frecuencia de aparicion en el conjunto de entrenamiento. Cada combinacion tarea/encoder se entrena con tres semillas independientes para reportar media y desviacion tipica.

## Capacidades

- Clasificacion multietiqueta de valores culturales (T1): devuelve, para un texto de hasta 512 subwords, el subconjunto de los ocho valores del Cultural Value Framework que el texto expresa, con probabilidad sigmoide por valor y umbral fijo de 0,5.
- Extraccion de tramos de valor (T2): etiqueta cada palabra de una frase segmentada con un esquema BIO de 17 etiquetas, permitiendo localizar la extension textual de cada valor.
- Multilingue: soporta textos en ingles, neerlandes y chino.
- Entrada de frases pre-segmentadas en palabras en T2, con la advertencia de sustituir palabras en blanco (como `\n`) por el token `unk` del tokenizador para reproducir el comportamiento del entrenamiento.
- Sin generacion de texto, sin capacidades de razonamiento conversacional, sin tool calling ni soporte de agentes: ambos modelos son clasificadores puros.
- Sin soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Catalogacion de patrimonio cultural en museos y archivos: T1 permite etiquetar automaticamente descripciones, fichas y textos historicos con los valores que expresan (social, historico, estetico, etc.), acelerando la revision manual en colecciones grandes en ingles, neerlandes o chino.
- Investigacion en humanidades digitales: T2 permite localizar exactamente en que fragmento de un documento se expresa un valor patrimonial, lo que sirve como paso previo a analisis cualitativos y a la extraccion de citas relevantes.
- Analisis de discursos y politicas publicas sobre patrimonio: aplicar T1 a corpus de informes o actas para medir que marcos de valor predominan (por ejemplo, economico frente a ecologico) y comparar distribuciones entre instituciones o regiones.
- Filtrado y triaje en pipelines de digitalizacion: usar T1 como clasificador previo barato para separar textos con contenido patrimonial relevante del resto antes de aplicar modelos mas costosos.
- Construccion de conjuntos de datos etiquetados a bajo coste: predictiones de los baselines revisadas por anotadores humanos para ampliar corpus etiquetados en dominios nuevos con convenciones de anotacion comparables a las de HEVA.
- Evaluacion de sistemas propios: las cifras de micro-F1 y de F1 de tramos del repositorio sirven como referencia para comparar modelos personalizados de extraccion de valores patrimoniales sobre el mismo benchmark.
- Busqueda semantica en archivos: indexar documentos junto con las etiquetas de T1 para habilitar consultas del tipo "documentos que expresan un valor historico" sin necesidad de modelos generativos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test, media ± desviacion tipica sobre tres semillas (seed13, seed14, seed15).

Tarea T1 (clasificacion multietiqueta de valores):

| Encoder | Micro-F1 | Macro-F1 | Hamming loss | Jaccard |
|---|---|---|---|---|
| mBERT | 0,747 ± 0,010 | 0,727 ± 0,010 | 0,087 ± 0,004 | 0,741 ± 0,008 |
| XLM-R | 0,758 ± 0,011 | 0,736 ± 0,008 | 0,081 ± 0,003 | 0,758 ± 0,011 |

Tarea T2 (extraccion de tramos):

| Encoder | F1 exacto de tramos | Fluor macro de tramos | F1 de solapamiento | Token F1 |
|---|---|---|---|---|
| mBERT | 0,272 ± 0,002 | 0,230 ± 0,006 | 0,557 ± 0,018 | 0,438 ± 0,032 |
| XLM-R | 0,272 ± 0,027 | 0,217 ± 0,014 | 0,546 ± 0,033 | 0,444 ± 0,022 |

Notas de interpretacion publicadas por el autor: el F1 de solapamiento cuenta un tramo predicho como correcto si solapa con un tramo de referencia del mismo valor; el Token F1 evalua el valor de cada palabra dentro de tramos de referencia o predichos. En T1, y excluyendo la coleccion de Yazd, el micro-F1 baja a 0,67 para mBERT y 0,68 para XLM-R.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Con un encoder de tamano base (unos 110-280 millones de parametros) en fp32, el peso del modelo (unicamente la subcarpeta seleccionada) queda en el orden de cientos de MB a algo mas de 1 GB; no es necesario descargar los 13,1 GB completos del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Cabe en RTX 3060, RTX 4060, RTX 4070 o RTX 4090; tambien en GPUs de datacenter como A100 o H100 sin restriccion practica.
- Ejecucion en CPU: viable para lotes pequenos, ya que se trata de inferencia de encoder con entradas de hasta 512 tokens.
- Opciones de despliegue: `transformers` (uso documentado en la model card con `AutoModelForSequenceClassification` y `AutoModelForTokenClassification`), carga por subcarpeta con `from_pretrained(repo, subfolder=...)`. No se documentan configuraciones especificas para vLLM, TGI, llama.cpp u Ollama (es un encoder con cabecera de clasificacion, no un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEVA baselines (XLM-R) | No disponible (~XLM-R base) | 512 subwords | Clasificacion multietiqueta y extraccion BIO de valores culturales | Apache 2.0 | Hugging Face (`ValantisAndreas/heva-baselines`, subcarpetas) |
| HEVA baselines (mBERT) | No disponible (~mBERT) | 512 subwords | Idem | Apache 2.0 | Hugging Face (mismas subcarpetas) |
| XLM-R base (FacebookAI/xlm-roberta-base) | No disponible | 512 subwords | Encoder general multilingue sin cabecera especifica | MIT (segun el repositorio del autor base) | Hugging Face |
| mBERT (google-bert/bert-base-multilingual-cased) | No disponible | 512 subwords | Encoder general multilingue sin cabecera especifica | Apache 2.0 | Hugging Face |

Nota: los backbones base no implementan la tarea; la comparacion relevante es entre mBERT y XLM-R ajustados dentro de HEVA, donde XLM-R obtiene ventaja en T1 (micro-F1 0,758 frente a 0,747) mientras que en T2 ambos empatan en F1 exacto de tramos (0,272) con diferencias minimas en el resto de metricas.

## Limitaciones y advertencias

- Desequilibrio de datos: el conjunto de entrenamiento esta dominado por la coleccion de Yazd; al excluirla, el micro-F1 de T1 cae a 0,67 (mBERT) y 0,68 (XLM-R), lo que indica peor generalizacion a otras colecciones.
- Convenciones de anotacion inconsistentes: cada coleccion sigue sus propias convenciones, y las metricas empeoran cuando una coleccion queda fuera del entrenamiento.
- Extraccion de tramos debil: el F1 exacto de tramos (0,272) es bajo, especialmente en fronteras exactas y en valores raros; el F1 de solapamiento (en torno a 0,55) indica que la localizacion aproximada es razonable pero la delimitacion precisa no lo es.
- Anotacion unica: cada texto se anoto una sola vez, por lo que no hay medida de acuerdo interanotador y el techo de rendimiento es incierto.
- Preprocesado sensible: en T2 es necesario sustituir palabras en blanco por el token `unk` del tokenizador antes de la tokenizacion; si no se hace, algunas predicciones cambian.
- Alcance linguistico limitado a ingles, neerlandes y chino; otros idiomas no estan cubiertos pese a que los backbones son multilingues.
- Modelos no generativos: no producen explicaciones, justificaciones ni texto libre; solo etiquetas. No son adecuados para conversacion ni para tareas fuera del Cultural Value Framework.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene verificar el aviso de licencia del repositorio y las condiciones del proyecto HEVA para los datos de entrenamiento.
- Uso en produccion: el umbral de 0,5 en T1 es fijo y proviene del benchmark; en dominios nuevos puede requerir recalibracion. Las metricas sobre test corresponden al split publico y no garantizan el mismo rendimiento en distribucion distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ValantisAndreas/heva-baselines
- Codigo, datos, tareas y resultados completos (HEVA toolkit): https://github.com/zzbn12345/HEVA_toolkit
- Modelo base mBERT: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Modelo base XLM-R: https://huggingface.co/FacebookAI/xlm-roberta-base
