# turkishai/bert-base-turkish-cased-ner

## Resumen

`turkishai/bert-base-turkish-cased-ner` es un modelo de reconocimiento de entidades nombradas (NER) en turco, obtenido mediante ajuste fino de `dbmdz/bert-base-turkish-cased` sobre una version revisada del corpus NER turco publicado por Stefan Schweter (nerdata.txt). El repositorio de `turkishai` es un espejo comunitario del trabajo original de `akdeniz27`; los pesos no se han modificado y solo se han anadido la nota de atribucion y la documentacion de licencia.

El modelo resuelve una tarea de etiquetado de tokens con siete clases en formato BIO (`O`, `B-PER`, `I-PER`, `B-ORG`, `I-ORG`, `B-LOC`, `I-LOC`), es decir, extraccion de personas, organizaciones y localizaciones. Con 110 millones de parametros y una ventana de 512 tokens, es un modelo encoder pequeno y rapido, adecuado para extraccion de informacion en produccion sobre texto turco.

Su relevancia actual es practica: ofrece un rendimiento reportado de F1 = 0.9593 en el conjunto de evaluacion del autor sobre un idioma con relativamente pocos recursos, con licencia MIT y pesos disponibles en safetensors, PyTorch y ONNX, lo que facilita su despliegue en pipelines de anonimizacion, indexado de entidades o preprocesado documental. Cabe senalar que el espejo registra cero descargas y cero likes en el momento de la consulta, por lo que la version de referencia recomendada es la del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (transformer bidireccional estilo BERT-base) para etiquetado de tokens |
| Parametros totales | 110.032.647 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (`max_length = 512` durante el ajuste fino) |
| Tipos de cuantizacion | no disponible (el repo entrega pesos en safetensors, PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (.bin), ONNX |
| Etiquetas NER | O, B-PER, I-PER, B-ORG, I-ORG, B-LOC, I-LOC |
| Tamano del repositorio | 1.3 GB |

## Arquitectura y entrenamiento

Se trata de un BERT encoder de base: representaciones contextuales bidireccionales con atencion completa, cabecera de clasificacion de tokens sobre las siete etiquetas BIO y tokenizador cased. El punto de partida es `dbmdz/bert-base-turkish-cased`, un BERT-base preentrenado en turco; el nexo entre el codificador y la salida de etiquetas es una capa lineal clasificatoria por token.

El ajuste fino se realizo sobre la version revisada del conjunto de datos NER turco (`nerdata.txt`, 2019) con los siguientes hiperparametros: `task = "ner"`, `batch_size = 8`, `max_length = 512`, `learning_rate = 2e-5`, `num_train_epochs = 3` y `weight_decay = 0.01`. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al ser un modelo discriminativo de etiquetado, lo habitual es un entrenamiento supervisado directo. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de entidades nombradas en turco: persona (PER), organizacion (ORG) y localizacion (LOC) con etiquetado BIO.
- Agrupacion de entidades en cadenas mediante el parametro `aggregation_strategy` (por ejemplo `first`) del pipeline `ner` de Transformers.
- Procesamiento de textos de hasta 512 tokens por fragmento.
- Salida de subpalabras con offsets para reconstruir la entidad sobre el texto original.
- Exportacion a ONNX y pesos en safetensors, aptos para inferencia acelerada.
- No tiene capacidades generativas: no produce texto, no razona de forma multi-paso, no llama a herramientas, no ejecuta codigo ni procesa imagenes o audio.
- Sin soporte multilingue: solo turco, aunque el tokenizador cased maneja el alfabeto turco en mayusculas y minusculas.

## Casos de uso

- Anonimizacion de documentos en turco: sustituir nombres de personas y organizaciones en historiales, contratos o expedientes antes de almacenarlos o compartirlos, aprovechando la clasificacion BIO y los offsets para reemplazar solo los tokens de la entidad.
- Extraccion de informacion en prensa turca: identificar PER, ORG y LOC en cientos de articulos en lotes de 512 tokens para construir grafos de menciones o alertas de cobertura.
- Enriquecimiento de motores de busqueda y bases documentales: indexar entidades detectadas como metadatos para filtrar juridicamente o geograficamente por persona, organizacion o lugar.
- Routing automatico de peticiones en mesa de ayuda: detectar empresa o ciudad citadas en el ticket para asignar la cola o el idioma de servicio correcto.
- Procesado de datos de CRM y formularios: consolidar nombres de clientes y empresas mencionados en notas libres para deduplicacion y normalizacion.
- Limpieza de corpus para entrenar otros modelos: etiquetar automaticamente entidades para filtrar o anonimizar datasets, reduciendo coste frente a anotacion manual.
- Monitorizacion de contenidos con ONNX: desplegar el modelo exportado a ONNX en CPU para analisis en tiempo casi real de flujos de texto en una arquitectura sin GPU.

## Benchmarks y rendimiento

Resultados de evaluacion reportados por el autor en el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9934 |
| F1 | 0.9593 |
| Precision | 0.9544 |
| Recall | 0.9643 |

Desglose en los conjuntos de test del articulo de Kuçuk, Kuçuk y Arici (2016):

| Test set | Acc. | Prec. | Rec. | F1 |
|---|---|---|---|---|
| 20010000 | 0.9946 | 0.9871 | 0.9463 | 0.9662 |
| 20020000 | 0.9928 | 0.9134 | 0.9206 | 0.9170 |
| 20030000 | 0.9942 | 0.9814 | 0.9186 | 0.9489 |
| 20040000 | 0.9943 | 0.9660 | 0.9522 | 0.9590 |
| 20050000 | 0.9971 | 0.9539 | 0.9932 | 0.9732 |
| 20060000 | 0.9993 | 0.9942 | 0.9942 | 0.9942 |
| 20070000 | 0.9970 | 0.9806 | 0.9439 | 0.9619 |
| 20080000 | 0.9988 | 0.9821 | 0.9649 | 0.9735 |
| 20090000 | 0.9977 | 0.9891 | 0.9479 | 0.9681 |
| 20100000 | 0.9961 | 0.9684 | 0.9293 | 0.9485 |
| Overall | 0.9961 | 0.9720 | 0.9516 | 0.9617 |

Nota: la metrica `accuracy` es poco informativa en NER porque la clase `O` domina en el corpus; el F1 macro o micro es la referencia util. El repositorio espejo no aporta evaluaciones propias ni comparaciones con otros modelos.

## Requisitos de hardware

- Inferencia en FP32: alrededor de 440 MB de pesos (110 millones de parametros) mas el overhead de activaciones correspondiente a 512 tokens.
- VRAM estimada: aproximadamente 1,5-2 GB en FP32 con lotes pequenos; en FP16 la incidencia de pesos baja a unos 220 MB.
- Cabe en cualquier GPU consumer reciente: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB. Tambien funcional en Apple Silicon y en CPU para lotes moderados.
- Despliegue: biblioteca Transformers (`AutoModelForTokenClassification`), exportacion a ONNX Runtime, y servidores de inferencia estandar como TGI o vLLM (aunque aqui el cuello de botella sera la latencia de tokenizacion, no la generacion).
- Latencia y throughput: no se han publicado mediciones. Estimacion orientativa: decenas de megabytes de texto por segundo en una GPU consumer para lotes pequenos, sin datos confirmados.
- El tamano total del repositorio (1,3 GB) incluye checkpoint PyTorch, safetensors y ONNX; para descargar solo una variante basta con filtrar los ficheros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| turkishai/bert-base-turkish-cased-ner (espejo) | 110.032.647 | 512 | tr | MIT | Espejo sin cambios de pesos, 0 descargas |
| akdeniz27/bert-base-turkish-cased-ner (original) | 110.032.647 | 512 | tr | MIT | Version de referencia del autor; F1 0.9593 |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 | tr | MIT | Base preentrenada, sin cabecera NER; requiere ajuste fino |
| Otros modelos NER turcos (modelos tipo XLM-R o BERT multilingues ajustados a NER) | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion suministrada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible; el conjunto de datos proviene de un corpus turco especifico, por lo que el rendimiento puede caer en dominios alejados (texto juridico, clinico, redes sociales).
- Riesgo de alucinacion: bajo en sentido generativo, pero existen errores de etiquetado y falsos positivos, especialmente en entidades no presentes en entrenamiento o con encabezados y sufijos turcos.
- Ventana de 512 tokens: textos mas largos deben fragmentarse con solapamiento; entidades que cruzan el limite puede perder anotacion.
- Fuera de alcance: el modelo solo devuelve entidades PER, ORG y LOC; no detecta fechas, cantidades, MISC ni otras categorias.
- Restricciones de licencia: MIT permite uso comercial, redistribucion y modificacion siempre que se conserve el aviso de copyright y la atribucion. El espejo pide citar tambien a los autores originales.
- Caveat de produccion: el repositorio espejo tiene 0 descargas y 0 likes; para garantizar trazabilidad conviene descargar los pesos del repositorio original, verificando hashes si el pipeline es sensible.
- Calidad en dominios distintos al corpus de evaluacion: no hay validacion publicada con datos de produccion, por lo que conviene hacer una evaluacion interna antes de sustituir un modelo existente.

## Enlaces

- Espejo comunitario: https://huggingface.co/turkishai/bert-base-turkish-cased-ner
- Modelo original: https://huggingface.co/akdeniz27/bert-base-turkish-cased-ner
- Commit de referencia usado por el espejo: https://huggingface.co/akdeniz27/bert-base-turkish-cased-ner/tree/99995f7d2be4b3a28c74f0d36ee97f8c04ee0571
- Modelo base preentrenado: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset NER turco (nerdata.txt): https://github.com/stefan-it/turkish-bert/files/4558187/nerdata.txt
- Articulo de referencia del corpus: https://ieeexplore.ieee.org/document/7495744
- Documentacion de token classification pipelines: https://huggingface.co/transformers/_modules/transformers/pipelines/token_classification.html
- Licencia MIT: https://opensource.org/license/mit
