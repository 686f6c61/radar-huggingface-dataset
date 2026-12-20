# vivtrea/xlmr-large-uk-persuasion-detection-parlamint-llm

## Resumen

`xlmr-large-uk-persuasion-detection-parlamint-llm` es un clasificador binario de texto en ucraniano que detecta si una frase parlamentaria contiene alguna tecnica de persuasion. Lo desarrolla `vivtrea` (Andrii Hovorov, Iryna Svyrydenko y Roman Pempus) como parte del proyecto de curso "Detecting and Classifying Persuasion Techniques in Ukrainian Parliamentary Texts" (UCU NLP 2026), y es un fine-tuning de `FacebookAI/xlm-roberta-large` sobre frases reales de la Verkhovna Rada extraidas de ParlaMint-UA 4.0 y etiquetadas por un LLM (Lapa).

El modelo resuelve una tarea concreta: dada una oracion de un debate parlamentario ucraniano, devolver `1 = persuasive` o `0 = neutral`. Es relevante como ejemplo reproducible de un pipeline de anotacion automatica con LLM para crear datos de entrenamiento en un idioma de recursos medios, y porque el propio autor lo publica junto a su contraparte de tamano base para comparar el efecto del tamano del encoder en una tarea de clasificacion de secuencia.

Conviene destacar que el autor lo declara explicitamente **undertrained**: en las dos primeras epocas el modelo solo predijo la clase mayoritaria y aun estaba mejorando cuando se detuvo el entrenamiento. Se mantiene publicado para reproducir el experimento, no como modelo recomendado de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificacion de secuencia |
| Parametros totales | 559.892.482 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); entrenado con max_length 256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch y con text-embeddings-inference) |
| Idiomas soportados | ucraniano (`uk`) para la tarea; el encoder base es multilingue (100 idiomas en XLM-R) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 2,3 GB) |
| Pipeline | text-classification |
| Etiquetas | `0 = neutral`, `1 = persuasive` |
| Modelo base | FacebookAI/xlm-roberta-large |
| Tamano del repo | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `xlm-roberta-large`, un encoder Transformer multilingue con 24 capas, 559,9 millones de parametros y vocabulario SentencePiece de 250.000 tokens. Sobre el encoder se anade una cabeza de clasificacion de secuencia que produce dos logits (neutral / persuasive); la inferencia se hace con argmax, equivalente a un umbral de 0,5 sobre P(persuasive).

Los datos de entrenamiento son 3.000 frases muestreadas de ParlaMint-UA 4.0 (transcripciones de la Verkhovna Rada de 2012 a 2023, licencia CC BY 4.0), restringidas a intervenciones regulares en ucraniano de entre 2 y 60 palabras, con una distribucion de longitudes emparejada al corpus polaco. El etiquetado lo hizo el LLM `lapa-llm/lapa-v0.1.3-instruct` con el prompt `lapa-v2` (directrices de SlavicNLP mas 20 ejemplos negativos, servido con vLLM en bf16); se descartaron 5 respuestas no parseables, quedando 2.995 filas. La etiqueta es 1 si el LLM asigno cualquiera de las 25 tecnicas de persuasion del esquema, y 0 en caso contrario. Del total se tomo una submuestra estratificada de 2.236 filas (`random_state=42`), dividida 90/10 de forma estratificada en 2.012 filas de entrenamiento y 224 de validacion.

Hiperparametros: max_length 256, learning rate 1,5e-5, batch size 8 con acumulacion de gradiente 2, 4 epocas, seleccion de la mejor epoca por F1 de validacion, entrenamiento en fp32 sobre una GPU Kaggle T4. El F1 de validacion por epoca fue 0,0, 0,0, 0,649 y 0,682: el modelo predijo solo "neutral" durante las dos primeras epocas y seguia mejorando al detenerse el entrenamiento, de ahi la advertencia de undertrained. No se aplicaron tecnicas de RLHF ni DPO (es un clasificador, no un modelo generativo).

## Capacidades

- Clasificacion binaria de texto en ucraniano: devuelve `persuasive` o `neutral` para una frase aislada.
- Deteccion de presencia de alguna de las 25 tecnicas de persuasion del esquema de SlavicNLP 2025 (Subtask 1), agregadas en una unica etiqueta binaria.
- Procesamiento de frases cortas de registro parlamentario (2-60 palabras en entrenamiento; acepta hasta 256 tokens sin truncado en la practica).
- Inferencia por lotes mediante `transformers` `pipeline` o `AutoModelForSequenceClassification`.
- Compatibilidad con endpoints y con text-embeddings-inference segun los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue potencial heredada de XLM-R, pero no evaluada ni entrenada fuera del ucraniano.

## Casos de uso

- Filtrado previo de corpus parlamentarios: pasar transcripciones de la Rada (o de otros parlamentos traducidos) por el clasificador para separar frases con carga persuasiva de las meramente informativas, y priorizar que segmentos revisar manualmente en un analisis de discurso.
- Anotacion asistida en proyectos de humanidades digitales: usar las puntuaciones del modelo como preetiquetado y corregir a mano, reduciendo el coste de anotar miles de intervenciones frente a la anotacion desde cero.
- Deteccion de propaganda en medios ucranianos: aplicar el modelo a titulares o frases de articulos para marcar contenido con tecnicas de persuasion, siempre con revision humana dado el ruido de las etiquetas LLM.
- Monitorizacion de debates en tiempo casi real: con 560 M de parametros y secuencias de 256 tokens, el coste por frase es bajo, lo que permite procesar un pleno completo en minutos sobre una sola GPU.
- Baseline academico y reproduccion: el modelo sirve como referencia de partida (F1 0,695 en el test polaco traducido) para comparar fine-tunings con datos anotados por humanos o con modelos de mayor calidad.
- Investigacion sobre calidad de etiquetas generadas por LLM: al existir una version base y una large entrenadas con el mismo pipeline de datos, permite estudiar como el tamano del encoder interactua con ruido de etiquetas.
- Clasificacion de comentarios o discurso politico en redes: como primera capa de un sistema de moderacion o analisis que marque mensajes con tecnicas persuasivas para revision.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test polaco (460 frases, 222 persuasivas, etiquetas humanas, traducidas al ucraniano con Lapa):

| Accuracy | Precision | Recall | F1 | Macro F1 |
|---|---|---|---|---|
| 0,698 | 0,678 | 0,712 | 0,695 | 0,698 |

Referencia interna: la version base del mismo proyecto (`vivtrea/xlmr-base-uk-persuasion-detection-parlamint-llm`) alcanza F1 0,729 en el mismo conjunto de test. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible, ni comparaciones con modelos externos.

Progresion del F1 de validacion por epoca durante el entrenamiento: 0,0, 0,0, 0,649, 0,682.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 2,3 GB de pesos mas activaciones; en la practica cabe en cualquier GPU con 4 GB o mas.
- En fp16/bf16: aproximadamente 1,2 GB de pesos, con margen amplio en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para procesamiento de grandes volumenes, A100 o H100 no aportan ventaja significativa porque el cuello de botella es el tamano del modelo, no la memoria.
- Cabe en consumer GPU y tambien en CPU para lotes pequenos, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con `pipeline`, `text-embeddings-inference` (tag del Hub), servidores de inferencia compatibles con endpoints, y exportacion a ONNX o cuantizacion dinamica de PyTorch para reducir memoria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por arquitectura (encoder de 560 M, secuencias de 256 tokens) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test polaco traducido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vivtrea/xlmr-large-uk-persuasion-detection-parlamint-llm` | 559,9 M | 512 (entrenado a 256) | 0,695 | no disponible | Hugging Face |
| `vivtrea/xlmr-base-uk-persuasion-detection-parlamint-llm` | ~278 M (XLM-R base) | 512 | 0,729 | no disponible | Hugging Face |
| `FacebookAI/xlm-roberta-large` (base sin fine-tuning) | 559,9 M | 512 | no aplica (no es clasificador de persuasion) | MIT (segun el modelo original) | Hugging Face |

No se dispone de datos publicados de otros clasificadores de tecnicas de persuasion en ucraniano en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo proyecto y al modelo base.

## Limitaciones y advertencias

- Modelo declarado undertrained por el autor: solo predijo la clase mayoritaria en las dos primeras epocas y seguia mejorando al finalizar el entrenamiento; se recomienda la version base del proyecto para uso real.
- Las etiquetas de entrenamiento provienen de un LLM (Lapa), no de anotadores humanos, y son ruidosas; el modelo aprende los sesgos y errores de ese anotador.
- Clasificacion a nivel de frase y sin contexto: no modela el discurso completo, la ironia ni la dependencia entre intervenciones.
- Evaluacion realizada sobre un test polaco traducido automaticamente al ucraniano, no sobre un test nativo ucraniano anotado por humanos; el rendimiento en datos reales ucranianos puede diferir.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Riesgo de falsos positivos y negativos en frases muy cortas (2-60 palabras en entrenamiento) y en textos fuera del registro parlamentario.
- Entrenado exclusivamente con datos de la Verkhovna Rada (2012-2023); puede generalizar mal a otros dominios o a variantes dialectales del ucraniano.
- No es un modelo generativo: no produce explicaciones ni tecnicas concretas, solo una etiqueta binaria con su probabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/xlmr-large-uk-persuasion-detection-parlamint-llm
- Version base del proyecto: https://huggingface.co/vivtrea/xlmr-base-uk-persuasion-detection-parlamint-llm
- Codigo del proyecto: https://github.com/vivtrea/2026_NLP_Course_Project_Detecting_Persuasion_UKRParlTexts
- Dataset de persuasion ParlaMint-UA: https://huggingface.co/datasets/vivtrea/parlamint-ua-persuasion
- ParlaMint-UA 4.0: http://hdl.handle.net/11356/1859
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- LLM anotador (Lapa): `lapa-llm/lapa-v0.1.3-instruct` (referencia en la model card, sin URL directa en la informacion disponible)
- Cita del esquema de persuasion: Piskorski et al. (2026), "A Corpus of Persuasion Techniques in Slavic Languages", LREC 2026 (sin URL en la informacion disponible)
