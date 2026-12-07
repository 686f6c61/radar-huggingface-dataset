# rolf-mozilla/french-embedding-e5-distilled

## Resumen

`rolf-mozilla/french-embedding-e5-distilled` es un modelo compacto de embeddings de frases para frances, publicado por el usuario rolf-mozilla en Hugging Face. Se construye como un estudiante destilado a partir de `intfloat/multilingual-e5-small`, cuyo vocabulario se ha podado a los 16k tokens XLM-R relevantes para texto frances, y se entrena con un teacher supervisado basado en `HPLT/hplt_bert_base_fr`. El resultado es un modelo BERT de 256 dimensiones de salida que ocupa 28,3 MB en formato ONNX int8.

El modelo resuelve el problema de disponer de embeddings de calidad para frances en entornos con recursos limitados: navegador, dispositivos moviles o edge computing. Frente a alternativas mas pesadas como `granite-embedding-97m-multilingual-r2` (98,2 MB) o el propio `multilingual-e5-small` (118,3 MB), ofrece un tamano mucho menor manteniendo e incluso superando sus metricas de recuperacion en frances segun la model card. La proyeccion a 256 dimensiones esta plegada en el grafo, de modo que la receta estandar de mean pooling mas normalizacion L2 produce el embedding directamente, sin necesidad de prefijos `query:` / `passage:`.

Es relevante ahora porque el ecosistema transformers.js y onnxruntime permite ejecutar modelos de embeddings directamente en el cliente, y este modelo esta especificamente optimizado para ese escenario: licencia MIT, exportacion ONNX con cuantizacion dinamica int8 y un pipeline de destilacion documentado paso a paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) derivado de `intfloat/multilingual-e5-small`, vocabulario podado a 16k tokens |
| Parametros totales | no disponible (repo de 0,1 GB; peso ONNX int8 de 28,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | int8 dinamica (`onnx/model_quantized.onnx`) y fp32 (`onnx/model.onnx`) |
| Idiomas soportados | frances (fr) unicamente |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); libreria transformers.js |
| Dimension de salida | 256 dimensiones |
| Modelo base | `intfloat/multilingual-e5-small` |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT heredado de `multilingual-e5-small`, con el vocabulario reducido a los 16k fragmentos XLM-R que aparecen en texto frances. Sobre esa base se anade una cabeza de proyeccion a 256 dimensiones que queda plegada dentro del grafo ONNX. El modelo se entrena mediante destilacion desde un teacher: `HPLT/hplt_bert_base_fr` afinado con SimCSE supervisado sobre pares franceses de uso comercial (titulo a entradilla de Wikipedia, frase a parrafo, pregunta a respuesta web de HPLT 2.0, y pares prompt-respuesta de OpenAssistant oasst1 y Aya).

El espacio objetivo de destilacion son los vectores del teacher con mean pooling, blanqueados (whitening ajustado sobre el corpus de destilacion) y truncados a 256 dimensiones. El estudiante se entrena sobre 1,2 millones de textos franceses (HPLT 2.0, Wikipedia FR, oasst1, Aya) con una combinacion de perdida coseno, divergencia KL sobre distribuciones de similitud in-batch y perdida contrastiva de pares, durante 3 epocas, seguidas de una pasada corta con lotes de vecinos cercanos por k-means que mejora el ranking fino dentro de un dominio estrecho. La exportacion final es a ONNX opset 17 con cuantizacion dinamica int8. No se usaron MS MARCO ni XNLI en el entrenamiento.

## Capacidades

- Generacion de embeddings de frases en frances para busqueda semantica y recuperacion de informacion.
- Extraccion de caracteristicas (`feature-extraction`) con pooling mean y normalizacion L2 integrados en la receta.
- Similitud semantica entre textos franceses, con vectores de 256 dimensiones.
- Ejecucion en navegador y en dispositivos mediante transformers.js y onnxruntime.
- No requiere prefijos `query:` / `passage:` en la entrada.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones web francesas: el modelo puede indexar documentos y consultas en el cliente con transformers.js, generando embeddings de 256 dimensiones en el navegador sin enviar texto a un servidor, gracias a sus 28,3 MB en int8.
- Recuperacion de memorias en asistentes personales: segun la model card, obtiene 0,740 de nDCG@5 en un conjunto de recuperacion de memorias por consulta en frances, lo que lo hace adecuado para sistemas de memoria a largo plazo en asistentes conversacionales.
- Deduplicacion y agrupacion de textos: agrupar articulos, tickets o mensajes similares calculando similitud coseno entre embeddings, con un coste de almacenamiento bajo (256 dimensiones por vector).
- Clasificacion de texto por similitud: usar los embeddings como caracteristicas para clasificadores ligeros o para comparar contra prototipos, con 0,804 de precision en la sonda MASSIVE-fr reportada.
- Filtrado y moderacion de contenido en frances: comparar mensajes entrantes contra embeddings de referencia de contenido permitido o problematico en tiempo real en el cliente.
- Busqueda dentro de aplicaciones moviles o de escritorio: al caber en 28,3 MB y ejecutarse con onnxruntime, puede integrarse en apps sin conexion para busqueda local sobre notas, correos o documentos del usuario.
- Sistemas RAG de bajo coste en frances: generar embeddings de fragmentos de documentos para recuperacion aumentada, con latencia baja y sin dependencia de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (frances, q8 ONNX, mismo pipeline de evaluacion para todas las filas):

| Modelo | Tamano | Memory retrieval nDCG@5 | SyntecRetrieval nDCG@5 | MASSIVE-fr probe acc |
|---|---|---|---|---|
| Este modelo | 28,3 MB | 0,740 | 0,739 | 0,804 |
| `ibm-granite/granite-embedding-97m-multilingual-r2` (q8) | 98,2 MB | 0,724 | 0,720 | 0,730 |
| `Xenova/multilingual-e5-small` (q8, con prefijos) | 118,3 MB | 0,614 | 0,712 | 0,769 |
| `Xenova/all-MiniLM-L6-v2` (q8) | 23,0 MB | 0,563 | 0,537 | 0,724 |

La model card advierte que diferencias inferiores a 0,01 estan dentro del ruido entre ejecuciones de la cuantizacion dinamica int8, y que SyntecRetrieval usa una muestra de 100 consultas cuya licencia no esta declarada en el Hub.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion; el peso int8 es de 28,3 MB y el fp32 es el grafo `onnx/model.onnx`.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) lo ejecuta con holgura, pero no es necesario.
- Cabe en cualquier GPU consumer y en hardware integrado; tambien en navegador y dispositivos moviles.
- Opciones de despliegue: transformers.js (navegador/Node), onnxruntime (Python, C++, etc.), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension salida | Licencia | Tamano int8 | Memory retrieval nDCG@5 |
|---|---|---|---|---|---|---|
| Este modelo | no disponible | 256 tokens | 256 | MIT | 28,3 MB | 0,740 |
| `ibm-granite/granite-embedding-97m-multilingual-r2` | 97M | no disponible | no disponible | no disponible | 98,2 MB | 0,724 |
| `Xenova/multilingual-e5-small` | no disponible (small) | no disponible | no disponible | MIT (base) | 118,3 MB | 0,614 |
| `Xenova/all-MiniLM-L6-v2` | no disponible | no disponible | no disponible | no disponible | 23,0 MB | 0,563 |

Frente a `all-MiniLM-L6-v2` es ligeramente mas grande (28,3 MB frente a 23,0 MB) pero claramente superior en recuperacion en frances. Frente a `granite-embedding-97m-multilingual-r2` es casi cuatro veces mas pequeno y supera ligeramente sus metricas en frances, aunque granite es multilingue. Frente a `multilingual-e5-small` es cuatro veces mas pequeno y mejora en recuperacion, a costa de perder el multilingue.

## Limitaciones y advertencias

- Solo frances: el tokenizador esta podado a frances y el uso en ingles o cross-lingual no esta probado.
- Entrenado con entradas de hasta 256 tokens; textos mas largos se truncan.
- Las puntuaciones de similitud no estan calibradas respecto a las de otros modelos; hay que reajustar cualquier umbral de similitud.
- Caveat de linaje: el modelo base `intfloat/multilingual-e5-small` es MIT, pero los datos de entrenamiento de Microsoft incluyen MS MARCO, con terminos no comerciales. Conviene revisarlo antes de uso comercial.
- Los datos de destilacion incluyen HPLT 2.0 (empaquetado CC0, pero el contenido web conserva sus derechos), Wikipedia FR (CC BY-SA 3.0 / GFDL) y OpenAssistant oasst1 y Aya (Apache 2.0).
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir similitudes espurias en dominios alejados del entrenamiento.
- Sesgos: no documentados en la model card; al entrenarse sobre datos web y de Wikipedia en frances, puede heredar sesgos de esas fuentes.
- Modelo con muy pocas descargas (65) y sin likes en el momento de la consulta; no hay validacion independiente de las metricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/rolf-mozilla/french-embedding-e5-distilled
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Teacher: https://huggingface.co/HPLT/hplt_bert_base_fr
- Alternativa comparada: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Alternativa comparada: https://huggingface.co/Xenova/multilingual-e5-small
- Alternativa comparada: https://huggingface.co/Xenova/all-MiniLM-L6-v2
- Libreria de despliegue: https://huggingface.co/docs/transformers.js
