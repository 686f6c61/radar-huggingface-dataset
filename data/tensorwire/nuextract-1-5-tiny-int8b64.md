# tensorwire/NuExtract-1.5-tiny-int8b64

## Resumen

NuExtract-1.5-tiny-int8b64 es una version cuantizada del modelo de extraccion estructurada numind/NuExtract-1.5-tiny, publicada por el usuario tensorwire. El modelo resuelve una tarea muy concreta: rellenar una plantilla JSON a partir de un texto de entrada, devolviendo la informacion extraida en un formato estructurado. Deriva de un fine-tune de Qwen/Qwen2.5-0.5B, por lo que hablamos de una arquitectura transformer de tipo Qwen2 con un tamano del orden de los 500 millones de parametros.

La relevancia de esta publicacion es operativa: es una cuantizacion a 8 bits con un formato bloqueado de 64 pesos y una escala FP16 por bloque (int8b64), repartida en ficheros safetensors por capa, pensada exclusivamente para el motor Tensorwire. El repositorio ocupa 1,00 GB, con 169 tensores en int8b64 (0,51 GB) y 122 tensores en FP16 (0,27 GB) que corresponden a embeddings, normalizaciones y sesgos.

Este no es un modelo de proposito general: es un extractor de JSON de una sola tarea. Los modelos y motores compatibles con el formato estandar safetensors de transformers o vLLM deben usar el repositorio original de NuMind, ya que este layout no se carga como modelo en esas herramientas. Las metricas publicadas por NuMind corresponden a los pesos originales, no a esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), 24 capas |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos con escala FP16 por bloque) en capas lineales y output head; FP16 en embeddings, normalizaciones y sesgos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors por capa (L00000.safetensors a L00023.safetensors y skeleton.safetensors), layout especifico del motor Tensorwire |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen2 de 24 capas, base Qwen2.5-0.5B, sobre el que NuMind realizo un fine-tune para la tarea de extraccion de entidades en JSON. Este repositorio no entrena nada: solo cuantiza y reempaqueta. Concretamente, las capas lineales y la output head pasan a int8b64 (cada fila se divide en bloques de 64 pesos, cada peso como entero con signo de 8 bits y una escala FP16 por bloque); en el proceso, los tensores originalmente en BF16 que pasan a FP16 pierden precision en valores muy pequenos. Ademas, embedding y output head, que en el original comparten matriz, se separan aqui en dos tensores: el embedding en FP16 y la output head cuantizada.

No hay informacion disponible sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la documentacion proporcionada. Tensorwire no ha publicado metricas de calidad de la cuantizacion y advierte que los pesos cuantizados son cercanos a los originales, pero no identicos, y que las respuestas pueden diferir.

## Capacidades

- Extraccion estructurada de informacion: dado un texto y una plantilla JSON (pasada como system prompt), el modelo rellena la plantilla con los datos extraidos.
- Generacion de texto y conversacion en el sentido tecnico de que usa un chat template, aunque su uso previsto es unicamente la extraccion.
- No soporta (o no hay evidencia de soporte): tool calling, razonamiento multi-paso, vision, audio, thinking mode.
- Soporte multilingue: no disponible.
- El chat template incluido (chat_template.jinja) construye el prompt original del autor: mensaje de sistema con la plantilla JSON y mensaje de usuario con el texto. No construye el prompt alternativo para textos largos con la parte "### Current:".
- Recomendacion de uso del autor original: temperatura 0 o muy proxima a 0.

## Casos de uso

- Extraccion de campos de contratos y facturas en pipelines documentales: se define una plantilla JSON con fechas, importes y partes, y el modelo devuelve un objeto estructurado serializable directamente a base de datos.
- Procesamiento de correos y formularios en atencion al cliente: extraccion de nombre, asunto, empresa y solicitante desde texto libre para enrutamiento automatico posterior.
- Enriquecimiento de registros en ETL: extraccion de entidades (ubicaciones, organizaciones, fechas) de descripciones textuales antes de cargarlas en un almacen de datos.
- Clasificacion y normalizacion de documentos legales: producir un JSON con tipo de documento, jurisdiccion y partes a partir de encabezados o resumenes.
- Extraccion en entornos aislados con el motor Tensorwire: al ser un formato int8b64 pensado para ese motor, encaja en despliegues donde se prescribe ese runtime y no llama.cpp, vLLM ni transformers.
- Verificacion de integridad de artefactos: el repositorio incluye MANIFEST.md5 para validar copias con md5sum antes de desplegar.
- Evaluacion de pipelines de extraccion estructurada con un modelo ligero de ~0,5B parametros como primer filtro, reservando modelos mayores para casos con baja confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de benchmark del modelo original corresponden a los pesos originales en el software de NuMind, no a esta cuantizacion, y no se incluyen numeros concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,00 GB en disco (0,51 GB de tensores int8b64 + 0,27 GB FP16, mas ficheros de configuracion y tokenizer). La VRAM real depende de la implementacion del motor Tensorwire y de la longitud de contexto activa; no se dispone de medicion oficial.
- GPU recomendadas: no disponible; al ser un modelo de ~0,5B parametros, cabe previsiblemente en GPUs consumer (por ejemplo, series RTX 30xx/40xx de NVIDIA), aunque no hay datos oficiales.
- Cabe en consumer GPU: si, segun el tamano del formato, pero sin confirmacion del autor.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es un fichero GGUF de llama.cpp y transformers/vLLM no pueden cargar este layout; para esos runtimes debe usarse numind/NuExtract-1.5-tiny.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad | Estado |
|---|---|---|---|---|---|---|
| tensorwire/NuExtract-1.5-tiny-int8b64 (este) | ~0,5B (Qwen2.5-0.5B base) | No disponible | safetensors por capa, int8b64 | MIT | Solo motor Tensorwire | 8-bit, reempaquetado |
| numind/NuExtract-1.5-tiny | ~0,5B | No disponible | safetensors estandar | MIT | transformers, vLLM | Original, FP/BF16 |
| NumExtract-1.5 (gama NuMind) | mayor que tiny | No disponible | safetensors | MIT | transformers, vLLM | Tamano familia grande, sin datos de este repo |
| Otros extractores JSON de ~0,5B (p. ej., fine-tunes de Qwen2.5) | ~0,5B | No disponible | safetensors/GGUF | Variada | Variables | No disponible en esta informacion |

No se dispone de comparativas cuantitativas de rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion: los pesos int8b64 son cercanos pero no identicos a los originales; las respuestas pueden diferir.
- Unica tarea soportada: rellenar una plantilla JSON a partir de un texto. No construye el prompt de textos largos (parte "### Current:") del ejemplo original.
- Los archivos solo se cargan con el motor Tensorwire. Usar transformers, vLLM o llama.cpp requiere descargar numind/NuExtract-1.5-tiny.
- La tasa de perdida de precision de la cuantizacion no esta medida ni documentada por el autor.
- Licencia MIT, pero el repositorio no contiene fichero de licencia ni nombra titular de derechos; el modelo base Qwen2.5-0.5B es Apache-2.0, cuyos terminos figuran copiados en LICENSE. No hay revision de NuMind sobre esta cuantizacion.
- Riesgo de alucinacion en la extraccion: los modelos de extraccion pequenos pueden inventar valores en plantillas con muchos campos o textos ruidosos; no se proporcionan metricas de precision/recall.
- Sesgos, idiomas y contexto: no disponible en la informacion proporcionada.
- El uso comercial esta amparado por MIT, pero conviene verificar la licencia del modelo base (Qwen2.5-0.5B, Apache-2.0) y las condiciones del fine-tune de NuMind antes de produccion.
- Recomendacion: temperatura 0 o muy cercana a 0 para estabilidad de la extraccion.

## Enlaces

- Repositorio este modelo: https://huggingface.co/tensorwire/NuExtract-1.5-tiny-int8b64
- Modelo base: https://huggingface.co/numind/NuExtract-1.5-tiny
- Licencia original del autor: https://huggingface.co/numind/NuExtract-1.5-tiny/blob/63e2e80c804d9c97f3f19a4aa25613e7beca83c9/README.md
- Revision fuente usada: https://huggingface.co/numind/NuExtract-1.5-tiny/tree/63e2e80c804d9c97f3f19a4aa25613e7beca83c9
