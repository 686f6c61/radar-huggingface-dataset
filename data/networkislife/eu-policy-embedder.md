# NetworkIsLife/eu-policy-embedder

## Resumen

eu-policy-embedder es un modelo de embeddings de frases (sentence-similarity) desarrollado por el usuario NetworkIsLife. Se trata de un encoder BERT pequeno, de 6 capas, 384 dimensiones y 23,18 millones de parametros, entrenado desde cero (sin pesos preentrenados) sobre texto legal y de politicas publicas de la Union Europea en ingles. Su proposito es generar embeddings de pasajes para modelado de topicos al estilo BERTopic y para medir similitud tematica entre fragmentos normativos.

El modelo aborda un problema concreto: los embeddings genericos no capturan bien la terminologia juridica europea ni la relacion entre propuestas de la Comision y actos adoptados sobre la misma materia. Para ello, el autor entrena en dos etapas (masked language modelling y ajuste contrastivo con InfoNCE) sobre aproximadamente 66.000 documentos de EUR-Lex y procedimientos del Parlamento Europeo, generando unos 2,4 millones de pasajes de entrenamiento.

Es relevante ahora porque ofrece una alternativa ligera y especializada (0,2 GB de repo) para pipelines de analisis normativo, recuperacion tematica y agrupacion de documentos legales, con una licencia aun sin decidir y un estado declarado de "research preview" privado, con evaluacion en curso. No es un modelo generativo: solo produce vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), 6 capas, 384 dimensiones |
| Parametros totales | 23.182.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (pasajes de hasta ~130 palabras; el texto mas largo se trunca) |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | ingles (en) |
| Licencia | other (sin decidir; pendiente de verificar la licencia de los corpus del Parlamento Europeo) |
| Formato de pesos | safetensors |
| Pooling | mean pooling estandar de sentence-transformers (incluye [CLS]/[SEP]) + normalizacion L2 |
| Tokenizer | BPE a nivel de byte, vocabulario de 32k, entrenado sobre el split de train |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas y 384 dimensiones de representacion, con un tokenizer BPE a nivel de byte de 32.000 tokens entrenado especificamente sobre el split de entrenamiento. No parte de pesos preentrenados: se inicializa aleatoriamente y se entrena en dos etapas. La etapa A consiste en masked language modelling durante 3 epocas (111.000 pasos, batch de 64). La etapa B aplica un ajuste contrastivo con perdida InfoNCE, temperatura 0,05, batch de 128 y 5.000 pasos.

La innovacion principal esta en la construccion de pares positivos: para cada pasaje, el positivo es otro pasaje del mismo documento o, con probabilidad 0,5, un pasaje del acto adoptado o propuesta de la Comision vinculada al mismo procedimiento, de modo que propuestas y actos sobre la misma materia quedan proximos en el espacio de embeddings. Los pasajes de documentos relacionados no se usan como negativos. Los documentos que son copias o versiones entre si se mantienen en el mismo split (train/dev/test) para evitar fuga de informacion. Los pesos exportados corresponden al paso 5.000 de la etapa B.

## Capacidades

- Generacion de embeddings de pasajes de hasta 256 tokens para tareas de similitud semantica y recuperacion tematica.
- Modelado de topicos con BERTopic, con guia del autor sobre stopwords y configuracion de topic words para evitar que numeros de actos y referencias al Diario Oficial dominen los topicos.
- Similitud de materia entre pasajes y entre documentos mediante vecinos mas cercanos.
- Recuperacion titulo a pasajes (MRR de 0,716 en dev).
- Vinculacion propuesta a acto adoptado (MRR de 0,928 en dev, aunque el propio autor advierte que no es una prueba justa por el uso de esos pares en entrenamiento).
- Capacidades multilingues: no disponibles; solo ingles.
- Tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponibles (no es un modelo generativo).

## Casos de uso

- Modelado de topicos de corpus normativo: agrupar decenas de miles de pasajes de EUR-Lex con BERTopic usando los embeddings como entrada, aplicando la configuracion de stopwords legales que recomienda el autor para obtener topicos centrados en materia y no en formula juridica.
- Analisis de produccion legislativa: medir la similitud tematica entre propuestas de la Comision y actos finalmente adoptados para estudiar continuidad o cambios de enfoque, aprovechando que el entrenamiento acerca propuestas y actos vinculados.
- Busqueda tematica de pasajes: dado un pasaje de referencia, recuperar fragmentos de otros documentos que traten la misma materia (Jaccard@10 de EuroVoc de 0,378 frente a 0,330 de TF-IDF + SVD).
- Enrutado y clasificacion interna de documentos: generar embeddings de pasajes y usarlos como caracteristicas en clasificadores ligeros para asignar descriptores EuroVoc o areas de politica, dado el bajo coste computacional del modelo.
- Deduplicacion y deteccion de solapamiento normativo: comparar pasajes entre actos para detectar contenidos repetidos o versiones equivalentes, aunque el autor advierte que el modelo captura materia mejor que redaccion literal.
- Prototipado de asistentes de consulta juridica: usar los embeddings como capa de recuperacion en un pipeline RAG sobre normativa europea en ingles, con un modelo generativo separado para la respuesta.
- Indexacion ligera en produccion: desplegar el encoder con text-embeddings-inference o sentence-transformers para generar indices de similitud sobre corpus de tamano medio con recursos modestos.

## Benchmarks y rendimiento

Resultados en el split de dev publicados en la model card (el split de test aun no se ha ejecutado):

| Tarea | Este modelo | TF-IDF + SVD | Diferencia [IC 95%] |
|---|---|---|---|
| Vecinos de materia, pasaje (EuroVoc Jaccard@10) | 0,378 | 0,330 | +0,048 [+0,045, +0,052] |
| Vecinos de materia, documento | 0,411 | 0,397 | +0,013 [+0,010, +0,016] |
| Titulo a pasajes (MRR) | 0,716 | 0,490 | +0,226 [+0,202, +0,249] |
| Propuesta a acto adoptado (MRR) | 0,928 | 0,898 | +0,030 [+0,009, +0,054] |

Notas del autor: en vecinos de materia, el azar se situa en torno a 0,10; la prueba propuesta a acto no es justa para este modelo porque los pares vinculados del split de train se usaron como positivos de entrenamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23 millones de parametros); en la practica, unos pocos cientos de MB con pesos en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, e incluso puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, y en CPU con throughput moderado.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (el repo esta marcado como compatible con endpoints), y exportacion a otros formatos mediante las utilidades de sentence-transformers.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| eu-policy-embedder | 23,2 M | 256 tokens | Ingles | other (sin decidir) | Entrenado desde cero en texto legal de la UE |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Ingles | Apache 2.0 | Embeddings genericos, destilado |
| TF-IDF + SVD (baseline del autor) | no aplica | no aplica | Ingles | no aplica | Baseline lexico en la model card |

La comparativa de rendimiento directa solo esta disponible frente al baseline TF-IDF + SVD recogido en la model card; no se han publicado comparaciones con all-MiniLM-L6-v2 ni con otros encoders en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre texto legal y de politicas de la UE en ingles; no se ha probado en otros dominios ni idiomas.
- Codifica materia mas que redaccion: es peor que TF-IDF para localizar un documento concreto (por ejemplo, el acto propio de una propuesta).
- Algunos topicos agrupan pasajes por forma juridica (listas, tablas, disposiciones finales) en lugar de por materia.
- La evaluacion usa EuroVoc como proxy de materia; la evaluacion humana esta en curso y no hay cifras del split de test.
- Estado de "research preview" privado: no es un modelo validado para produccion.
- Licencia sin decidir: no hay autorizacion clara para uso comercial y debe verificarse la licencia de los corpus del Parlamento Europeo utilizados antes de cualquier publicacion. El contenido de EUR-Lex es reutilizable con atribucion (Decision 2011/833/UE).
- Riesgo de alucinacion: no aplica en sentido generativo, pero los embeddings pueden producir vecinos tematicamente erroneos en pasajes atipicos o muy cortos.
- El truncado a 256 tokens implica perdida de informacion en documentos largos; hay que trocear en pasajes de unas 130 palabras.
- El rendimiento en la tarea propuesta a acto esta inflado por el diseno del entrenamiento y no debe interpretarse como capacidad de generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NetworkIsLife/eu-policy-embedder
- EUR-Lex (corpus de origen): https://eur-lex.europa.eu
- Decision 2011/833/UE sobre reutilizacion de documentos de la Comision: https://eur-lex.europa.eu/eli/dec/2011/833/oj
- BERTopic (uso recomendado): https://github.com/MaartenGr/BERTopic
- sentence-transformers: https://www.sbert.net
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
