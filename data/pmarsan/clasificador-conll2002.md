# pmarsan/clasificador-conll2002

## Resumen

`pmarsan/clasificador-conll2002` es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning del modelo base `mrm8488/electricidad-base-discriminator`, un discriminador de la familia ELECTRA entrenado en español. El autor, pmarsan, lo ha publicado en Hugging Face con el pipeline `token-classification`, lo que lo orienta a tareas de etiquetado a nivel de token como el reconocimiento de entidades nombradas (NER). El nombre del modelo sugiere que se ha ajustado sobre el corpus CoNLL-2002, un conjunto de referencia para NER en español y neerlandés.

El modelo cuenta con 109.267.209 parámetros (dato extraído de los pesos en safetensors) y un tamaño de repositorio de 0,4 GB. La model card es automática, generada por el Trainer de Hugging Face, y no incluye descripción funcional, datos de entrenamiento ni limitaciones declaradas. Aun así, recoge métricas de evaluación del conjunto de validación: pérdida 0,2047, precisión 0,6094, recall 0,6585, F1 0,6330 y accuracy 0,9433.

Su relevancia es acotada pero concreta: sirve como ejemplo de ajuste de un ELECTRA español para NER y como punto de partida para pipelines de etiquetado de entidades en castellano. No obstante, la ausencia de documentación, de licencia declarada y de resultados de benchmarks publicados limita seriamente su uso en producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador), transformer encoder |
| Parametros totales | 109.267.209 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no declarada) |
| Idiomas soportados | no disponibles (modelo base entrenado en espanol; no declarado explicitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `mrm8488/electricidad-base-discriminator`, un discriminador ELECTRA de tamano base entrenado en espanol. ELECTRA emplea un esquema de preentrenamiento con deteccion de tokens reemplazados (replaced token detection), en el que un generador produce sustituciones y un discriminador aprende a identificar que tokens han sido reemplazados. El resultado es un encoder tipo transformer que se aprovecha como extractor de representaciones para tareas downstream.

El fine-tuning se realizo con el Trainer de Hugging Face sobre un dataset no especificado en la model card (aparece como "None dataset"), presumiblemente CoNLL-2002 segun el nombre del modelo. Los hiperparametros declarados son: learning rate 2e-05, batch de entrenamiento 8 con acumulacion de gradientes de 8 (batch efectivo 64), 3 epocas, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y mixed precision nativa (AMP). No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa, lo cual es coherente con un modelo discriminativo de clasificacion.

## Capacidades

- Clasificacion de tokens a nivel de token (token classification), orientada a tareas de etiquetado secuencial como NER.
- Reconocimiento de entidades nombradas en espanol, presumiblemente segun el esquema de CoNLL-2002 (persona, organizacion, lugar y miscelanea), aunque el esquema exacto no se declara.
- Salida de logits por token y por clase, compatible con el pipeline `token-classification` de transformers.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en la infraestructura de Hugging Face.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento; no es un modelo generativo.

## Casos de uso

- Extraccion de entidades en textos periodisticos: dado un articulo en espanol, el modelo etiqueta personas, organizaciones y lugares para alimentar indices de busqueda o bases de datos editoriales. Es adecuado porque el pipeline de token classification devuelve directamente las entidades con sus offsets.
- Anonimizacion de datos personales en documentos: aplicar el modelo sobre textos antes de almacenarlos permite detectar nombres de personas y organizaciones y sustituirlos por marcadores. Requiere validacion previa por el F1 moderado (0,6330) declarado.
- Preprocesado para pipelines de NLP: usar las etiquetas de entidades como caracteristicas de entrada en tareas posteriores (resumen, clasificacion de documentos, analisis de sentimiento a nivel de entidad).
- Enriquecimiento de bases de datos CRM: procesar correos y notas de clientes para extraer nombres de empresas y localidades y completar campos estructurados.
- Construccion de un sistema de busqueda semantica: indexar entidades detectadas para permitir consultas filtradas por organizacion o lugar en un corpus documental.
- Prototipado academico y docencia: servir como ejemplo reproducible de fine-tuning de ELECTRA en espanol para NER, dado su tamano manejable y su publicacion en Hugging Face.
- Moderacion y analisis de contenido: detectar menciones a personas u organizaciones en comentarios o foros para revision manual o para estudios de mencion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) y su model-index declara una lista de resultados vacia. Los unicos datos disponibles son las metricas de evaluacion del conjunto de validacion durante el entrenamiento:

| Metrica | Valor (epoca 3, final) |
|---|---|
| Loss | 0,2047 |
| Precision | 0,6094 |
| Recall | 0,6585 |
| F1 | 0,6330 |
| Accuracy | 0,9433 |

Evolucion por epoca:

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,3435 | 0,3802 | 0,4294 | 0,4033 | 0,9148 |
| 2 | 0,2218 | 0,5966 | 0,6334 | 0,6145 | 0,9407 |
| 3 | 0,2047 | 0,6094 | 0,6585 | 0,6330 | 0,9433 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para pesos (109 M parametros x 4 bytes), mas activaciones y buffer de tokens; en la practica, menos de 1 GB para secuencias cortas.
- VRAM estimada en FP16: alrededor de 0,22 GB para pesos, con overhead adicional; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). No requiere GPU de datacenter.
- Cabe en GPU consumer y tambien en CPU para inferencia por lotes pequenos, dado su tamano.
- Opciones de despliegue: pipeline `token-classification` de transformers, TGI (Text Generation Inference no aplica a clasificacion), vLLM no aplica, llama.cpp no aplica (no hay GGUF), ONNX Runtime y Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pmarsan/clasificador-conll2002 | 109,3 M | no disponible | Token classification (NER) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~109 M | no disponible | Modelo base ELECTRA (encoder) | no disponible | Hugging Face |
| Modelos NER en espanol de la familia BERT/RoBERTa (p. ej. variantes fine-tuned sobre CoNLL-2002) | 110-125 M tipicamente | 512 tokens tipicamente | Token classification (NER) | variable | Hugging Face |

La comparativa cuantitativa no es posible con los datos disponibles: no se han publicado resultados de benchmarks del modelo ni de alternativas en la informacion proporcionada. La comparacion se limita a parametros y categoria de tarea.

## Limitaciones y advertencias

- La model card es automatica e incompleta: no describe el dataset de entrenamiento, el esquema de etiquetas ni los usos previstos.
- El F1 declarado (0,6330) es moderado para NER; el rendimiento real en produccion puede ser inferior segun el dominio y el esquema de etiquetas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion de entidades.
- No se declara licencia, lo que impide asumir permisos de uso comercial; es necesario contactar con el autor antes de usarlo en produccion.
- No se declaran idiomas soportados; aunque el modelo base es en espanol, el ajuste podria haber alterado el comportamiento multilingue.
- Longitud de contexto no declarada; los modelos ELECTRA base suelen limitarse a 512 tokens, pero no se confirma en esta ficha.
- Sesgos conocidos: no documentados; los sesgos del corpus CoNLL-2002 (predominantemente noticias) pueden trasladarse al modelo.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se han publicado resultados de benchmarks estandar que permitan comparar con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmarsan/clasificador-conll2002
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
