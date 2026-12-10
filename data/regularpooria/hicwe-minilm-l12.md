# regularpooria/HiCWE-MiniLM-L12

## Resumen

HiCWE-MiniLM-L12 es un codificador de frases (sentence encoder) especializado en seguridad de software, desarrollado por el usuario regularpooria. Su funcion es mapear la descripcion de una vulnerabilidad CVE (Common Vulnerabilities and Exposures) a las entradas CWE (Common Weakness Enumeration) mas probables dentro de la vista CWE-699 *Software Development*, que organiza las debilidades en una jerarquia de categorias y subcategorias. El modelo parte de `sentence-transformers/all-MiniLM-L12-v2` y se afina con un objetivo contrastivo sensible a la jerarquia, de modo que una descripcion CVE queda proxima tanto a su categoria padre como a su CWE hija en un espacio de embeddings compartido.

Tecnicamente es un transformer BERT de 12 capas con 33,36 millones de parametros, embeddings de 384 dimensiones y una longitud maxima de secuencia de 512 tokens. El ajuste fino se realizo mediante LoRA (rango 64, alpha 128) sobre las proyecciones de atencion, fusionado despues en los pesos base, por lo que la inferencia es una unica pasada de un SentenceTransformer estandar. Se distribuye bajo licencia Apache 2.0 en formatos safetensors y ONNX.

Su relevancia actual reside en que resuelve una tarea concreta de retrieval asimetrico (CVE a CWE) con un coste computacional minimo: el repo ocupa 0,2 GB y el modelo cabe en cualquier GPU de consumo. Frente al encoder sin afinar, mejora el recall de categoria de 0,386 a 0,789 en Recall@1 y el recall de CWE hija plana de 0,346 a 0,754, lo que lo hace util para triaje automatizado de vulnerabilidades en pipelines de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (all-MiniLM-L12-v2), 12 capas, ajuste fino con LoRA |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension de embedding | 384 |
| Pooling | mean pooling + normalizacion L2 (similitud coseno) |
| Modelo base | sentence-transformers/all-MiniLM-L12-v2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un BERT de 12 capas y 384 dimensiones de embedding, con pooling por media y normalizacion L2, heredado de all-MiniLM-L12-v2. El ajuste fino se aplico con LoRA de rango 64, alpha 128 y dropout 0 sobre las proyecciones `query`, `key`, `value` y `dense` de la atencion, y posteriormente se fusiono en los pesos base, de forma que en produccion se ejecuta como un SentenceTransformer convencional sin adaptadores separados.

El entrenamiento emplea MultipleNegativesRankingLoss con la receta *hierarchy-full* (Receta A), compuesta por tres tareas: `cve_to_cwe` (CVE a su propia CWE, con una CWE hermana y una CWE parecida de otra categoria como negativos duros), `cve_to_category` (CVE a su categoria padre, con la categoria mas cercana como negativo duro) y `cwe_geometry` (CWE a CWE hermana, acercando hermanas y alejando parecidas de otras categorias). Los negativos duros se minaron con el encoder sin afinar. El texto del lado CWE se representa como titulo del nodo, su resumen y los titulos de sus hijos inmediatos. El corpus es la vista CWE-699 *Software Development* extraida de cwe.mitre.org, y las descripciones CVE proceden del dataset `zefang-liu/cve-and-cwe-mapping-dataset` (CVEs de 1999 a 2021), enriquecidas y normalizadas. El split se realizo por identificador de CVE, estratificado por CWE primaria, para evitar fugas entre train y test. Se entrenaron 3 epocas con learning rate 1e-4, batch de 64 y warmup lineal del 5%.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y retrieval.
- Mapeo de descripciones CVE a categorias CWE y a CWEs hijas mediante busqueda en dos etapas (categoria y luego descendientes).
- Clasificacion de debilidades de software dentro de la vista CWE-699 *Software Development*.
- Retrieval asimetrico CVE a CWE por similitud coseno.
- Extraccion de caracteristicas (feature extraction) para pipelines de busqueda semantica.
- Interoperabilidad directa con sentence-transformers, text-embeddings-inference y endpoints compatibles.
- Intercambiable con la variante ligera HiCWE-MiniLM-L6-v2, ya que ambas producen embeddings de 384 dimensiones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Triaje automatizado de vulnerabilidades: dado un CVE recien publicado, el modelo genera su embedding y lo compara contra los nodos CWE para asignar automaticamente una debilidad probable, reduciendo el trabajo manual de clasificacion en equipos de respuesta a incidentes.
- Priorizacion de parches: al mapear un CVE a su CWE hija, los equipos pueden consultar la guia de mitigacion asociada a esa debilidad y estimar la explotabilidad, usando la busqueda en dos etapas para mayor precision.
- Enriquecimiento de bases de datos de seguridad: integrado en un pipeline que procesa feeds de CVE, el modelo anade etiquetas CWE a cada entrada con embeddings de 384 dimensiones almacenables en bases vectoriales.
- Busqueda semantica en repositorios de vulnerabilidades: permite consultar un corpus de CVEs por descripcion libre y recuperar entradas similares, aprovechando la similitud coseno sobre embeddings normalizados.
- Analisis de codigo y revision de seguridad: combinado con un clasificador de fragmentos de codigo, el encoder ayuda a relacionar hallazgos de analisis estatico con categorias CWE conocidas.
- Deduplicacion y agrupacion de CVEs: agrupar vulnerabilidades con descripciones semanticamente proximas para consolidar informes y evitar duplicados en sistemas de gestion de incidencias.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB y requerir una unica pasada de inferencia, puede ejecutarse en CPU o en GPUs de consumo dentro de servicios de seguridad con latencia baja.

## Benchmarks y rendimiento

Recall@k sobre CVEs publicados entre 2023 y 2025, no vistos durante el entrenamiento. El recall de categoria usa la busqueda en dos etapas; el recall de CWE hija se reporta restringido a las categorias predichas (*hier.*) y sobre toda la taxonomia (*flat*).

| Objetivo | Modelo | @1 | @3 | @5 |
|---|---|---|---|---|
| Categoria | Baseline (L12 sin afinar) | 0,386 | 0,632 | 0,744 |
| Categoria | HiCWE-MiniLM-L12-v2 | 0,789 | 0,867 | 0,897 |
| Categoria | Clasificador SOTA (mulliken/cwe-predictor) | 0,802 | 0,862 | 0,869 |
| CWE hija (hier.) | Baseline (L12 sin afinar) | 0,236 | 0,306 | 0,344 |
| CWE hija (hier.) | HiCWE-MiniLM-L12-v2 | 0,726 | 0,770 | 0,787 |
| CWE hija (flat) | Baseline (L12 sin afinar) | 0,346 | 0,446 | 0,496 |
| CWE hija (flat) | HiCWE-MiniLM-L12-v2 | 0,754 | 0,824 | 0,850 |
| CWE hija (flat) | Clasificador SOTA (mulliken/cwe-predictor) | 0,655 | 0,753 | 0,779 |

Segun la model card, el afinado mejora todos los objetivos respecto al encoder sin afinar. En categoria iguala al clasificador SOTA en k=3 y lo supera a partir de k=5; en CWE hija plana lo supera en todos los valores de k. La variante L6 afinada queda a menos de unos 4 puntos en categoria y CWE hija jerarquica, y practicamente igual en CWE hija plana, lo que sugiere que el limite esta en los datos de entrenamiento mas que en la capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33,36 millones de parametros en fp32 ocupan aproximadamente 134 MB, mas activaciones y overhead del runtime); en fp16 o int8, aun menos.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o L4. En GPUs de consumo funciona sin problema en RTX 4090, RTX 3090, RTX 3060 o incluso en iGPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con mas de 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, ONNX Runtime, y endpoints compatibles con la libreria; tambien es viable servirla con FastAPI o similar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Embedding | Licencia | Enfoque |
|---|---|---|---|---|---|
| HiCWE-MiniLM-L12-v2 | 33,36 M | 512 | 384 | apache-2.0 | Encoder afinado para CVE a CWE |
| HiCWE-MiniLM-L6-v2 | no disponible | 512 | 384 | apache-2.0 | Variante ligera del mismo autor, intercambiable |
| all-MiniLM-L12-v2 | no disponible | 512 | 384 | apache-2.0 | Encoder base sin afinar, uso general |
| mulliken/cwe-predictor | no disponible | no disponible | no disponible | no disponible | Clasificador SOTA de CWE |

La ventaja principal de HiCWE-MiniLM-L12-v2 frente al encoder base es el salto en recall (de 0,386 a 0,789 en categoria @1 y de 0,346 a 0,754 en CWE hija plana @1). Frente al clasificador mulliken/cwe-predictor, ofrece un rendimiento comparable o superior en CWE hija y una arquitectura de embeddings reutilizable para retrieval, aunque se desconoce su licencia y tamano. La variante L6 es una alternativa mas ligera con perdida de precision acotada.

## Limitaciones y advertencias

- La taxonomia esta fijada a la vista CWE-699 *Software Development*; no cubre otras vistas ni taxonomias de debilidades.
- El modelo solo soporta ingles; las descripciones CVE en otros idiomas no estan contempladas.
- Riesgo de alucinacion: al ser un encoder de retrieval, no genera texto, pero puede asignar CWEs incorrectas cuando la descripcion es ambigua o muy generica; conviene usar la busqueda en dos etapas y revisar el top-k.
- El entrenamiento se limita a CVEs de 1999 a 2021; aunque la evaluacion usa CVEs de 2023 a 2025, el dominio puede desviarse con el tiempo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia de los datos de entrenamiento (dataset de terceros y contenido de MITRE).
- El modelo no ofrece tool calling, agentes ni capacidades multimodales; su uso esta acotado a embeddings y similitud.
- No se documentan variantes cuantizadas oficiales ni benchmarks de latencia, lo que dificulta planificar el rendimiento en produccion.
- El numero de descargas (22) y likes (1) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/regularpooria/HiCWE-MiniLM-L12-v2
- Variante ligera: https://huggingface.co/regularpooria/HiCWE-MiniLM-L6-v2
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Dataset de mapeo CVE-CWE: https://huggingface.co/datasets/zefang-liu/cve-and-cwe-mapping-dataset
- Clasificador CWE de referencia: https://huggingface.co/mulliken/cwe-predictor
- Taxonomia CWE-699: https://cwe.mitre.org/
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
