# vladlinv/ru-pii-ner-gliner

## Resumen

ru-pii-ner-gliner es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en documentos en ruso. Lo desarrolla el usuario vladlinv y se distribuye como un fine-tuning completo de fastino/gliner2.5-multi-v1, un extractor de arquitectura GLiNER2.5. Su proposito es localizar y clasificar identificadores que permiten vincular a una persona con un documento: nombre, direccion, fecha, telefono y correo, pero tambien datos de pasaporte, SNILS, INN, numeros bancarios, medicos, judiciales, notariales, laborales, academicos, de propiedad, de transporte, de billetes y pedidos, cuentas y codigos internos.

La relevancia del modelo esta en su enfoque: la mayoria del PII en documentos reales no son nombres ni telefonos, sino identificadores que no se pueden capturar con expresiones regulares fiables. El modelo se entrena con anotacion basada en contexto y alineada con la ley federal rusa 152-FZ, de modo que distingue datos de personas de datos de organizaciones. Con 287 millones de parametros y una ventana de 4096 tokens, procesa la mayoria de documentos completos en una sola pasada.

La arquitectura GLiNER2.5 predice directamente los limites de la entidad en lugar de clasificar todos los fragmentos posibles, lo que permite entidades de longitud arbitraria y mantiene la latencia estable en documentos largos. Las etiquetas se pasan en tiempo de inferencia, por lo que se pueden renombrar o ampliar sin reentrenar, aunque la calidad declarada solo esta garantizada para el conjunto de etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (extractor de entidades basado en transformer, fine-tuning completo de fastino/gliner2.5-multi-v1) |
| Parametros totales | 287.355.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens por pasada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso como idioma principal; el dataset incluye aproximadamente un 6% de ejemplos en ingles, bielorruso, uzbeko, kazajo, kirguis, tayiko, armenio, georgiano y azerbaiyano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria gliner2) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de fastino/gliner2.5-multi-v1, un extractor GLiNER2.5. A diferencia de los enfoques clasicos de NER por token, GLiNER predice de forma directa los limites de inicio y fin de cada entidad y despues la empareja con cada etiqueta proporcionada en la entrada. Esto elimina la restriccion de longitud de entidad y evita el coste cuadratico de evaluar todos los fragmentos candidatos, por lo que la velocidad se mantiene estable en documentos extensos. La lista de etiquetas no esta fijada en los pesos: se suministra junto al texto, lo que permite adaptar el esquema sin reentrenar, aunque el rendimiento declarado corresponde solo a las etiquetas oficiales.

El entrenamiento se realizo sobre un dataset completamente sintetico de 4097 ejemplos, construido en varias fases: definicion juridica del alcance del PII y de las reglas de anotacion, generacion y aumentacion de documentos, y revision manual de una parte de los ejemplos. Cubre documentos personales, documentacion laboral e interna de organizaciones, materiales corporativos y administrativos, documentos juridicos y normativos, contratos, documentacion comercial, financiera, contable y bancaria, documentos oficiales y registrales, materiales medicos, sociales y educativos, documentacion tecnica y de produccion, documentos de propiedad y transporte, correspondencia, registros, formularios y tablas. Incluye variantes de OCR deficiente, HTML, Markdown y otros formatos. La anotacion es conservadora: ante la duda sobre a quien pertenece un dato, se marca como personal, pero los datos de organizaciones y valores de referencia no vinculados a personas quedan sin marcar. El dataset contiene 7790 entidades PERSON, 1918 LOCATION, 4514 DATE, 1548 PHONE, 1004 EMAIL y 22466 PII.

## Capacidades

- Extraccion de entidades nombradas con limites exactos (spans) y clasificacion por etiqueta.
- Deteccion de PII en ruso: personas, ubicaciones, fechas, telefonos y correos, mas una clase generica PII que agrupa identificadores de pasaporte, migracion, SNILS, INN, numeros bancarios, medicos, judiciales, notariales, laborales, academicos, de propiedad, transporte, billetes, pedidos, cuentas y codigos internos.
- Etiquetas definidas en tiempo de inferencia: se pueden renombrar o anadir nuevas sin reentrenar, aunque la calidad no esta garantizada fuera del esquema oficial.
- Entidades de longitud arbitraria: direcciones largas, datos bancarios y identificadores compuestos no se truncan.
- Procesamiento de documentos completos de hasta 4096 tokens en una sola pasada.
- Robustez ante texto ruidoso: variantes de OCR deficiente, HTML y Markdown incluidas en el entrenamiento.
- Capacidad multilingue limitada: aproximadamente un 6% de ejemplos en ingles, bielorruso, uzbeko, kazajo, kirguis, tayiko, armenio, georgiano y azerbaiyano.
- Salida estructurada con texto, posicion de inicio y fin de cada entidad, apta para pipelines de anonimizacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Anonimizacion y redaccion de documentos legales: el modelo localiza identificadores de pasaporte, SNILS, INN y numeros bancarios que las expresiones regulares no capturan de forma fiable, y devuelve los spans exactos necesarios para sustituirlos por marcadores antes de compartir el documento.
- Cumplimiento del 152-FZ en procesos internos: una organizacion rusa puede ejecutar el modelo sobre expedientes de empleados, contratos y documentacion de RRHH para inventariar que datos personales contiene cada documento y donde aparecen.
- Desidentificacion de historiales medicos y documentacion social: la clase PII generica permite detectar numeros de historia clinica, identificadores de seguros y datos de prestaciones, manteniendo intactos los datos de la institucion.
- Enmascarado previo a entrenamiento de modelos: en pipelines de generacion de datasets, el modelo filtra PII de correos, formularios y registros antes de que el texto llegue a un corpus de entrenamiento o a un servicio externo.
- Revision de contratos y documentacion notarial: la deteccion contextual distingue datos de la persona de datos de la organizacion, lo que reduce el sobremarcado en contratos mercantiles y escrituras.
- Procesamiento de correspondencia y formularios con OCR deficiente: el entrenamiento incluye variantes de OCR ruidoso, HTML y Markdown, lo que lo hace util en digitalizacion de archivos escaneados y correos corporativos.
- Triaje de solicitudes de acceso o supresion: dado un documento, el modelo extrae todos los identificadores asociados a una persona para localizar registros relacionados en un sistema de gestion documental.

## Benchmarks y rendimiento

Validacion sobre 405 documentos y 4134 entidades. Las metricas son estrictas: un span solo cuenta si sus limites coinciden exactamente con la referencia. Coverage es una metrica mas laxa que mide la proporcion de entidades de referencia totalmente cubiertas por predicciones de la misma clase.

| Clase | Entidades | Precision | Recall | F1 | Coverage |
|---|---:|---:|---:|---:|---:|
| PERSON | 789 | 93,28% | 91,51% | 92,39% | 92,52% |
| LOCATION | 249 | 88,94% | 74,30% | 80,96% | 78,31% |
| DATE | 562 | 89,64% | 75,44% | 81,93% | 78,11% |
| PHONE | 136 | 95,04% | 84,56% | 89,49% | 86,03% |
| EMAIL | 62 | 100,00% | 87,10% | 93,10% | 87,10% |
| PII | 2336 | 89,91% | 80,86% | 85,15% | 83,05% |
| Total | 4134 | 90,83% | 81,98% | 86,18% | 84,06% |

Sensibilidad al umbral de decision (por defecto 0,5):

| Umbral | Precision | Recall | F1 | TP | FP | FN |
|---:|---:|---:|---:|---:|---:|---:|
| 0,02 | 0,834 | 0,838 | 0,836 | 3464 | 689 | 670 |
| 0,10 | 0,868 | 0,834 | 0,851 | 3447 | 522 | 687 |
| 0,30 | 0,897 | 0,828 | 0,861 | 3422 | 392 | 712 |
| 0,50 | 0,908 | 0,820 | 0,862 | 3389 | 342 | 745 |
| 0,70 | 0,917 | 0,810 | 0,860 | 3349 | 302 | 785 |
| 0,90 | 0,929 | 0,795 | 0,857 | 3286 | 252 | 848 |
| 0,99 | 0,947 | 0,707 | 0,809 | 2922 | 164 | 1212 |

No se han publicado resultados en benchmarks estandar de NER (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB para los pesos (287 millones de parametros), mas overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM. Una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de documentos largos conviene 8 GB o mas. A100 y H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer sin problema, incluidas GPUs de gama media y portatiles con 6 GB de VRAM.
- Opciones de despliegue: la libreria oficial gliner2 (AutoExtractor) con soporte CUDA; el modelo es un extractor de entidades, no un generador, por lo que no aplican vLLM, TGI ni llama.cpp en su forma habitual.
- Latencia y throughput: no se han publicado datos en la informacion disponible. La arquitectura GLiNER evita evaluar todos los fragmentos candidatos, por lo que la latencia no deberia crecer con la longitud de las entidades, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vladlinv/ru-pii-ner-gliner | 287 M | 4096 tokens | GLiNER2.5, NER zero-shot con etiquetas en inferencia | Apache 2.0 | Hugging Face |
| metrika-labs/ru-pii-ner-gliner2.5 | no disponible | no disponible | GLiNER2.5, NER de PII en ruso | no disponible | Hugging Face |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | GLiNER2.5 multilingue, modelo base | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado en ruso: el rendimiento en otros idiomas no esta garantizado, aunque el dataset incluya un 6% de ejemplos en otras lenguas.
- La calidad declarada corresponde exclusivamente al conjunto de etiquetas de la model card. Con etiquetas renombradas o nuevas, el rendimiento puede degradarse.
- Dataset de entrenamiento completamente sintetico: aunque parte de los ejemplos se reviso manualmente, la distribucion puede no cubrir todos los formatos y dominios de documentos reales.
- Recall moderado en LOCATION (74,30%) y DATE (75,44%): en produccion conviene ajustar el umbral segun el coste relativo de falsos positivos y falsos negativos; el umbral 0,30 ofrece un F1 ligeramente superior al 0,5.
- Riesgo de alucinacion de spans: al predecir limites directamente, puede generar entidades inexistentes o con limites incorrectos en texto atipico; la validacion estricta de spans es obligatoria en pipelines de anonimizacion.
- Anotacion conservadora: ante ambiguedad, el modelo tiende a marcar como PII, lo que puede producir sobremarcado en documentos con datos de organizaciones.
- Sesgos derivados de la normativa rusa: la definicion de PII sigue el 152-FZ y la practica judicial rusa, por lo que puede no alinearse con el RGPD u otras legislaciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base fastino/gliner2.5-multi-v1 debe verificarse por separado.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su unica funcion es la extraccion de entidades.
- No se han publicado datos de cuantizacion ni de despliegue en formatos distintos de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vladlinv/ru-pii-ner-gliner
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Modelo relacionado de metrika-labs: https://huggingface.co/metrika-labs/ru-pii-ner-gliner2.5
- Repositorio del proyecto ru-pii: https://github.com/metrika-labs/ru-pii
- Libreria gliner2: no disponible
