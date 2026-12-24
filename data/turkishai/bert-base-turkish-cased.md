# turkishai/bert-base-turkish-cased

## Resumen

`turkishai/bert-base-turkish-cased` es una réplica comunitaria del modelo BERTurk en su variante *cased* para turco, publicado en el Hub por la cuenta `turkishai`. No se trata de un modelo nuevo: la model card indica explícitamente que se copian los pesos de `dbmdz/bert-base-turkish-cased` sin modificar e que solo se añaden la atribución y la documentación de licencia. El modelo original lo desarrolla el equipo MDZ Digital Library (dbmdz) de la Biblioteca Estatal de Baviera.

El modelo resuelve la necesidad de disponer de un encoder BERT entrenado específicamente en turco, un idioma con morfología aglutinante y un volumen de datos de pretraining menor que el de lenguas como el inglés. Se utiliza como base para tareas de comprensión del lenguaje natural: clasificación de secuencias, etiquetado de tokens (NER, PoS), extracción de características y *fine-tuning* supervisado. No es un modelo generativo.

Con 111.243.010 parámetros de pesos completos según los metadatos del Hub, formato BERT base, y entrenado sobre un corpus de 35 GB y 4.404.976.662 tokens, es una opción ligera y madura para NLP en turco. El repositorio ocupa 3,2 GB porque empaqueta pesos en PyTorch, TensorFlow, JAX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 111.243.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BERT base estándar, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base estándar: un transformer encoder bidireccional de 12 capas, con entrenamiento de *masked language modeling* y *next sentence prediction* propio de BERT. La model card no desglosa hiperparámetros adicionales, pero los metadatos del Hub confirman 111.243.010 parámetros.

El pretraining se realizó sobre un corpus de 35 GB y 4.404.976.662 tokens, compuesto por el corpus turco OSCAR filtrado y segmentado por frases, un volcado reciente de Wikipedia, varios corpus OPUS y un corpus adicional proporcionado por Kemal Oflazer. El entrenamiento se ejecutó en una TPU v3-8 durante 2 millones de pasos, con acceso proporcionado por el TensorFlow Research Cloud de Google. La model card no menciona uso de RLHF, DPO ni innovaciones técnicas adicionales. La variante es *cased*, es decir, distingue mayúsculas y minúsculas en el vocabulario.

## Capacidades

- Codificación contextual de texto en turco con sensibilidad a mayúsculas y minúsculas.
- Clasificación de secuencias: análisis de sentimiento, detección de spam, categorización de noticias y similares tras *fine-tuning*.
- Etiquetado de tokens secuencial: NER y PoS tagging, con resultados reportados en el repositorio `stefan-it/turkish-bert`.
- Extracción de embeddings para búsqueda semántica, similitud y *clustering*.
- Relleno de máscaras (*masked language modeling*) y puntuación de frases.
- No soporta generación de texto libre, tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: limitado al turco; no hay evidencia de rendimiento en otras lenguas.

## Casos de uso

- Clasificación de sentimiento en reseñas de productos en turco: *fine-tuning* de la capa de clasificación sobre un dataset etiquetado, con inferencia rápida al ser un encoder de 111 millones de parámetros.
- Reconocimiento de entidades nombradas en noticias turcas: etiquetado de personas, organizaciones y lugares aprovechando la variante *cased* para preservar pistas de mayúsculas.
- Análisis de partes de la oración (PoS) en pipelines lingüísticos: base para herramientas de procesamiento morfológico en turco.
- Búsqueda semántica y recuperación documental: generación de embeddings de frases para indexar documentos turcos y hacer búsqueda por similitud vectorial.
- Moderación de contenidos en plataformas de habla turca: clasificador de toxicidad o spam entrenado sobre el modelo base.
- Anonimización de datos: detección de entidades personales en textos turcos antes de almacenarlos en un sistema conforme a protección de datos.
- Clasificación de tickets de soporte: enrutado automático de peticiones por categoría y prioridad con un coste de inferencia bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio `stefan-it/turkish-bert` para resultados de PoS tagging y NER, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos, en torno a 1 GB contando activaciones para secuencias de hasta 512 tokens.
- VRAM estimada en fp16: aproximadamente 0,25 GB de pesos, alrededor de 0,6 GB con overhead.
- Cabe con holgura en cualquier GPU de consumo: GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares; también funciona en CPU para cargas de baja concurrencia.
- GPU de centro de datos (A100, H100, L4, T4) para despliegues de alto *throughput* con *batching*.
- Opciones de despliegue: Hugging Face Transformers, vLLM en modo encoder, Text Embeddings Inference (TEI), ONNX Runtime y TensorFlow Serving (hay checkpoints en TF). No se proporciona GGUF en la información disponible, por lo que llama.cpp requeriría conversión previa.
- Latencia y *throughput* estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `turkishai/bert-base-turkish-cased` | 111.243.010 | no disponible | MIT | Hub (copia) | Réplica sin cambios de pesos de dbmdz |
| `dbmdz/bert-base-turkish-cased` | 111.243.010 | no disponible | MIT | Hub (original) | Fuente original, misma arquitectura |
| `dbmdz/bert-base-turkish-uncased` | misma familia | no disponible | MIT | Hub | Variante sin distinción de mayúsculas |
| `xlm-roberta-base` | 278.000.000 aprox. | 512 | MIT | Hub | Multilingüe; alternativa si se necesita cobertura de varios idiomas |

No se dispone de cifras de rendimiento comparativo en la información proporcionada para cuantificar diferencias de precisión entre estos modelos.

## Limitaciones y advertencias

- Réplica: este repositorio no ha modificado los pesos; cualquier incidencia o mejora debe reportarse a los autores originales (`dbmdz`), no a `turkishai`.
- No es un modelo generativo: no produce texto libre ni responde instrucciones; su uso requiere *fine-tuning* o extracción de características.
- Sesgos: entrenado sobre OSCAR, Wikipedia y OPUS, por lo que puede heredar los sesgos de esas fuentes; la model card no documenta análisis de sesgo.
- La longitud máxima de contexto no se indica en la información disponible; en BERT base estándar está limitada a 512 tokens, lo que impide procesar documentos extensos sin troceado.
- Idioma: solo turco; el rendimiento fuera del turco no está validado.
- Licencia MIT: permisiva, permite uso comercial y modificación con atribución; es necesario conservar el aviso de copyright original y citar a los autores.
- Repositorio de 3,2 GB: descargar todas las variantes de framework puede ser costoso en ancho de banda; conviene seleccionar únicamente los ficheros safetensors o PyTorch.
- Descargas y *likes* en cero en el momento de la consulta: la copia no ha recibido tracción, por lo que conviene preferir el repositorio original para actualizaciones.

## Enlaces

- Hugging Face (copia): https://huggingface.co/turkishai/bert-base-turkish-cased
- Modelo original: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Licencia MIT: https://opensource.org/license/mit
- Repositorio de resultados (NER, PoS): https://github.com/stefan-it/turkish-bert
- Repositorio de issues de BERTs de dbmdz: https://github.com/dbmdz/berts/issues/new
- Hub de dbmdz: https://huggingface.co/dbmdz
- Corpus OSCAR: https://traces1.inria.fr/oscar/
- Corpus OPUS: http://opus.nlpl.eu/
