# scienceverse/bibr-ref-line-tagger-v2

## Resumen

bibr Reference Line Tagger v2 es un modelo ONNX de etiquetado de secuencias de lineas orientado a la extraccion de referencias bibliograficas en documentos cientificos. Lo desarrolla el autor scienceverse y se distribuye bajo licencia Apache 2.0. No es un modelo generativo ni un LLM: es un tagger de secuencias basado en una red BiGRU con 128 unidades ocultas, exportado a ONNX (2.3 MB), cuyo unico cometido es clasificar cada linea de un documento como parte o no de una secuencia de referencias bibliograficas.

El problema que resuelve es concreto y recurrente en pipelines de mineria de literatura cientifica: identificar con precision donde empieza y donde termina el bloque de referencias de un articulo, incluso en PDFs ruidosos o con maquetacion irregular. La version 2 mejora a la v1 en todos los conjuntos de evaluacion publicados, con incrementos de hasta 0.28 puntos porcentuales de F1 en la tarea de deteccion de entrada al bloque de referencias.

Su relevancia practica radica en la relacion entre rendimiento y coste: alcanza F1 por encima de 0.99 en la mayoria de los benchmarks de documentos limpios con un modelo de 2.3 MB que se ejecuta sobre onnxruntime, sin necesidad de GPU. Incluye ademas una puerta de confianza calibrada que permite filtrar decisiones de baja certeza. El modelo fue entrenado con 59.569 articulos de PMC Open Access y arXiv, cubriendo 12,61 millones de lineas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU con 128 unidades ocultas, exportada a ONNX |
| Parametros totales | no disponible (pesos ONNX de 2,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera por secuencias de lineas) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencias basado en una red neuronal recurrente bidireccional con compuertas (BiGRU) de 128 unidades ocultas. Trabaja sobre secuencias de lineas del documento y produce una etiqueta por linea, orientada a delimitar el bloque de referencias bibliograficas. La innovacion principal no esta en la arquitectura, sino en el enfoque "geometry-based": el tagger aprovecha la geometria y disposicion de las lineas del documento en lugar de depender unicamente del contenido textual, lo que explica su robustez en documentos con maquetaciones diversas.

El entrenamiento utilizo 59.569 articulos de PMC Open Access y arXiv, con un total de 12,61 millones de lineas de referencia, sin solapamiento con los conjuntos de evaluacion. El modelo incorpora una puerta de confianza calibrada con `max_abs_prob_diff = 1.11e-5` y cero cambios de decision sobre 541.999 lineas, lo que garantiza estabilidad en la calibracion. El bundle de distribucion paso las verificaciones `bundle check` (resultado `ok`) y `bundle scan` (0 hits), con checksums registrados en `checksums.json` bajo el esquema `release-checksums@1`.

## Capacidades

- Etiquetado de secuencias de lineas para delimitar bloques de referencias bibliograficas en documentos cientificos.
- Deteccion de la linea de entrada al bloque de referencias (entry detection) con F1 superior a 0.99 en documentos limpios.
- Robustez ante documentos ruidosos y maquetaciones de revista irregulares.
- Puerta de confianza calibrada para descartar o marcar predicciones de baja certeza.
- Ejecucion ligera sobre onnxruntime, sin dependencia de GPU.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de referencias en pipelines de mineria de literatura: el modelo identifica el bloque de referencias de cada PDF antes de aplicar un parser de citas, reduciendo errores en la fase de segmentacion.
- Indexacion de repositorios cientificos: al procesar grandes volumenes de articulos de PMC o arXiv, el tagger permite separar cuerpo y bibliografia de forma automatica y a bajo coste.
- Construccion de grafos de citacion: una delimitacion precisa del bloque de referencias es el paso previo para extraer citas y enlazarlas, y este modelo aporta F1 superior a 0.99 en documentos limpios.
- Procesamiento por lotes en CPU: al ser un ONNX de 2.3 MB ejecutable con onnxruntime, puede desplegarse en servidores sin GPU para clasificar miles de documentos por hora.
- Limpieza de corpus para entrenamiento: permite eliminar o aislar las secciones de bibliografia de corpus cientificos antes de usarlos en otras tareas.
- Verificacion de integridad documental: la puerta de confianza calibrada permite marcar documentos donde la deteccion es dudosa para revision manual, en lugar de propagar errores.
- Preprocesado en sistemas de revision sistematica: automatiza la localizacion de referencias en lotes de articulos recuperados por busquedas bibliograficas.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1 de deteccion de entrada, v1 frente a v2):

| Benchmark | Articulos | F1 v1 | F1 v2 | Delta |
|---|---:|---:|---:|---:|
| `test_clean` (PMC+arXiv) | 2.568 | 0.9943 | 0.9971 | +0.28 pp |
| `test_journal_clean` | 785 | 0.9946 | 0.9970 | +0.24 pp |
| `test_noisy` | 693 | 0.9922 | 0.9936 | +0.14 pp |
| `test_journal_noisy` | 448 | 0.9996 | 0.9997 | +0.01 pp |
| `ext_gold86` | 86 | 0.9987 | 0.9991 | +0.04 pp |
| `ext_shard00` | 1.155 | 0.9590 | 0.9598 | +0.08 pp |
| `ext_shard01` | 999 | 0.9792 | 0.9793 | +0.01 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de LLM, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU mediante onnxruntime.
- GPU recomendadas: no necesarias; cualquier CPU es suficiente para la inferencia.
- Cabe en cualquier equipo consumer: el artefacto ONNX ocupa 2,3 MB.
- Opciones de despliegue: onnxruntime (libreria declarada), integrable en pipelines Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 entry detection | Licencia |
|---|---|---|---|---|---|
| bibr-ref-line-tagger-v2 | BiGRU-128 ONNX | no disponible (2,3 MB) | no disponible | 0.9971 (`test_clean`) | Apache 2.0 |
| bibr-ref-line-tagger-v1 | BiGRU ONNX | no disponible | no disponible | 0.9943 (`test_clean`) | Apache 2.0 |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa publicada es contra la version anterior del mismo autor, que la v2 supera en los siete conjuntos de evaluacion.

## Limitaciones y advertencias

- El modelo solo realiza etiquetado de lineas para delimitar referencias bibliograficas; no extrae ni parsea los campos de cada cita.
- El rendimiento cae en los conjuntos `ext_shard00` (F1 0.9598) y `ext_shard01` (F1 0.9793), por debajo de los benchmarks de documentos limpios; conviene validar en el dominio objetivo.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en documentos no cientificos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos o negativos en la delimitacion del bloque.
- Aunque la licencia es Apache 2.0, el autor no documenta restricciones adicionales para uso comercial; verificar el bundle distribuido y sus checksums antes de desplegar.
- El repositorio registra 0 descargas y 0 likes, y el modelo no cuenta con pipeline declarado en Hugging Face; la madurez de la integracion en produccion debe evaluarse con pruebas propias.
- El modelo fue creado en diciembre de 2026; verificar la vigencia de la version y de los checksums publicados.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-ref-line-tagger-v2
- Model card del autor (incluida en el repositorio de Hugging Face): https://huggingface.co/scienceverse/bibr-ref-line-tagger-v2
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
