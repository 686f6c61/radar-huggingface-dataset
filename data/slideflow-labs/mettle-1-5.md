# slideflow-labs/mettle-1.5

## Resumen

mettle-1.5 es un modelo fundacional de extraccion de caracteristicas (feature extraction) especializado en patologia computacional e histopatologia, desarrollado por slideflow-labs. Se trata de un fine-tuning del modelo bioptimus/H-optimus-0, un transformer de vision preentrenado sobre imagenes histologicas, que mettle-1.5 adapta para generar representaciones densas de alta calidad sobre teselas (tiles) de portaobjetos digitales de tejido.

El modelo resuelve un problema concreto en el pipeline de patologia digital: obtener embeddings robustos y transferibles de imagenes de tejido teñido con H&E u otras tinciones, que sirvan como base para tareas downstream como clasificacion de subtipos tumorales, deteccion de metastasis, prediccion de biomarcadores o recuperacion por similitud. Con 1.136.353.296 parametros (aproximadamente 1,14 mil millones) y pesos en safetensors, se posiciona como un extractor de caracteristicas de tamano medio, adecuado para inferencia por lotes sobre grandes colecciones de teselas.

La relevancia actual del modelo radica en la creciente adopcion de modelos fundacionales de vision en patologia como sustitutos de extractores entrenados especificamente por tarea, lo que reduce la necesidad de reentrenamiento por cada nuevo problema clinico. La licencia cc-by-nc-nd-4.0 restringe el uso comercial y la creacion de obras derivadas, y el acceso esta restringido en Hugging Face, requiriendo aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (fine-tuning de bioptimus/H-optimus-0); detalles internos no disponibles |
| Parametros totales | 1.136.353.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; el contexto equivale al tamano de imagen de entrada, no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje natural) |
| Licencia | cc-by-nc-nd-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

mettle-1.5 deriva de bioptimus/H-optimus-0, un modelo fundacional de vision para histopatologia. La arquitectura subyacente es un transformer de vision, aunque la model card disponible no detalla la configuracion exacta de capas, dimensiones ocultas, numero de cabezas de atencion ni el tamano de parche (patch size) utilizado. El modelo se distribuye con codigo personalizado (tag custom_code), lo que implica que su carga requiere confiar en la implementacion remota del repositorio.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus de imagenes histologicas, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO (poco habituales en modelos de vision). Tampoco se detalla el procedimiento de fine-tuning respecto al modelo base: no se especifica si se congelaron capas, que tarea de preentrenamiento se uso (contrastiva, enmascaramiento, etc.) ni la resolucion de entrenamiento. Toda esta informacion figura como no disponible en la documentacion accesible.

## Capacidades

- Extraccion de caracteristicas (embeddings) de imagenes de tejido histologico, principalmente teselas de portaobjetos digitales.
- Generacion de representaciones vectoriales para tareas downstream de clasificacion, regresion y recuperacion por similitud.
- Procesamiento de imagenes de patologia computacional (histopatologia, tinciones H&E y potencialmente otras).
- No es un modelo generativo de texto: no produce lenguaje natural.
- Soporte de tool calling / function calling: no disponible (no aplica a un extractor de caracteristicas).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponibles (modelo de vision, sin modulo linguistico).
- Capacidades especiales: orientado a feature extraction como tarea principal declarada en el pipeline de Hugging Face.

## Casos de uso

- Clasificacion de subtipos tumorales: los embeddings generados por mettle-1.5 sobre teselas de tejido pueden alimentar un clasificador ligero (regresion logistica o MLP) entrenado con pocas muestras etiquetadas, aprovechando la representacion transferible del modelo base.
- Deteccion de metastasis en ganglios linfaticos: extraer caracteristicas de cada tesela del portaobjetos y agregarlas para entrenar un detector binario de tejido metastasico, reduciendo el coste de anotacion frente a entrenar un CNN desde cero.
- Prediccion de biomarcadores moleculares: usar los embeddings como entrada a modelos de regresion que estimen estado mutacional o expresion genica a partir de morfologia, una aplicacion habitual de los modelos fundacionales en patologia.
- Recuperacion de imagenes por similitud (image retrieval): indexar los embeddings de una coleccion de teselas y permitir busquedas de casos morfologicamente similares para apoyo diagnostico o docencia.
- Control de calidad de portaobjetos: detectar artefactos, tejido mal teñido o regiones no diagnosticas comparando la distribucion de embeddings frente a un conjunto de referencia.
- Investigacion traslacional y cohortes retrospectivas: generar representaciones de grandes archivos de portaobjetos para estudios de asociacion morfologia-desenlace, dado que el modelo procesa teselas de forma independiente y escala bien en inferencia por lotes.
- Preentrenamiento de modelos de multiple-instance learning (MIL): servir como extractor fijo de caracteristicas para arquitecturas MIL que operan a nivel de portaobjetos completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,14 mil millones de parametros en precision FP16, los pesos ocupan aproximadamente 2,3 GB; en FP32, unos 4,5 GB. A ello hay que sumar memoria para activaciones y lotes de imagenes, por lo que se recomienda un minimo de 8-12 GB de VRAM para inferencia por lotes en FP16.
- GPU recomendadas: NVIDIA A100, H100 o L40S para procesamiento de grandes volumenes de teselas; RTX 4090 o RTX 3090 para desarrollo y lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) en FP16.
- Opciones de despliegue: la libreria declarada es transformers, por lo que la via principal es `AutoModel` con codigo personalizado (requiere `trust_remote_code=True`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas orientadas a modelos de lenguaje y este es un modelo de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| slideflow-labs/mettle-1.5 | 1.136.353.296 | no disponible | cc-by-nc-nd-4.0 | Hugging Face, acceso restringido |
| bioptimus/H-optimus-0 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros extractores de patologia (p. ej. UNI, Virchow, Prov-GigaPath) | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. Se sabe que mettle-1.5 es un fine-tuning de H-optimus-0, por lo que su rendimiento deberia ser igual o superior al del modelo base en las tareas para las que fue ajustado, pero no se aportan cifras que lo confirmen.

## Limitaciones y advertencias

- Licencia cc-by-nc-nd-4.0: prohibe el uso comercial y la creacion de obras derivadas, lo que impide su integracion en productos o servicios de pago y limita su uso a investigacion y evaluacion no comercial.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la reproducibilidad.
- Codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar el codigo antes de usarlo en entornos de produccion.
- Es un modelo de vision sin capacidades linguisticas: no procesa texto ni mantiene conversaciones.
- Sesgos conocidos: no documentados en la informacion disponible; como modelo entrenado sobre datos histologicos, puede heredar sesgos de representacion de poblaciones, tinciones o escaneres del corpus de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir predicciones erroneas si se usan fuera de la distribucion de tejidos o tinciones con los que fue entrenado.
- Limitaciones de contexto o idioma: al ser un modelo de vision, el concepto de contexto linguistico no aplica; no se especifica la resolucion de entrada soportada ni el tamano de tesela recomendado.
- Caveat para produccion: la ausencia de benchmarks publicados y de documentacion detallada sobre el entrenamiento dificulta justificar su eleccion frente a alternativas consolidadas en un entorno clinico regulado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slideflow-labs/mettle-1.5
- Modelo base: https://huggingface.co/bioptimus/H-optimus-0
- Paper referenciado en los tags (arXiv:2611.31536): https://arxiv.org/abs/2611.31536
