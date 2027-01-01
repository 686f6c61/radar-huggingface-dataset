# zooai/zen-embedding-0.6B

## Resumen
Zen Embedding 0.6B (ID `zooai/zen-embedding-0.6B`) es un modelo de embeddings de texto denso orientado a recuperación (retrieval), búsqueda semántica y generación aumentada con recuperación (RAG). Lo publica la organización Zoo Labs Foundation como edición derivada mediante ajuste fino del modelo canónico `zenlm/zen-embedding-0.6B`, desarrollado bajo el paraguas de Zen LM por Hanzo AI y Zoo Labs Foundation.

El modelo deriva de la familia Qwen3, tal como indican los tags del repositorio (`qwen3`), y cuenta con 595.776.512 parámetros en pesos (aproximadamente 0,6 B), con un repositorio de 1,2 GB en formato safetensors. Su tarea declarada en el Hub es `feature-extraction` y se distribuye con la librería `sentence-transformers`, lo que permite obtener representaciones vectoriales de frases o documentos con un par de líneas de código.

Su relevancia radica en la licencia Apache-2.0, que permite uso comercial sin restricciones de atribución más allá de las condiciones estándar de la licencia, y en su tamaño contenido, que lo hace desplegable en infraestructura modesta. No obstante, el repositorio no aporta datos sobre dimensiones del vector, longitud máxima de secuencia ni evaluaciones de recuperación, por lo que las secciones correspondientes quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3 (transformer); arquitectura interna no detallada en la model card |
| Parametros totales | 595.776.512 (aproximadamente 0,6 B) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 1,2 GB) |

## Arquitectura y entrenamiento
Zen Embedding 0.6B emplea una arquitectura basada en transformer, heredada de la familia Qwen3 segun los tags del repositorio, adaptada a la extraccion de representaciones vectoriales de texto mediante la libreria `sentence-transformers`. El modelo se presenta como un ajuste fino del canonico `zenlm/zen-embedding-0.6B`, segun declaran los metadatos de relacion con el modelo base.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, el metodo de entrenamiento (clasificacion contrastiva, MLM, etc.) ni si se utilizaron tecnicas de refinamiento como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica como decodificacion especulativa o atencion lineal; toda esta informacion debe considerarse no disponible a partir del repositorio.

## Capacidades
- Extraccion de embeddings densos de texto para similitud semantica y busqueda vectorial.
- Generacion de representaciones para consultas y pasajes, orientada a sistemas de recuperacion y RAG.
- Integracion directa con la libreria `sentence-transformers` mediante `SentenceTransformer("zooai/zen-embedding-0.6B")`.
- Compatibilidad con la libreria `text-embeddings-inference` y con endpoints compatibles segun los tags del Hub.
- Soporte bilingue para ingles y chino, segun el campo de idiomas del repositorio.
- Uso en pipelines de indexacion vectorial y sistemas de feature extraction.
- No se mencionan en la informacion disponible capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Busqueda semantica interna: indexar documentacion tecnica en ingles o chino y recuperar fragmentos relevantes por similitud vectorial, aprovechando que el modelo etiqueta los idiomas en y zh y es un modelo de embedding denso.
- RAG sobre base de conocimiento corporativa: generar embeddings de los chunks de documentos y de las preguntas del usuario, y usar los primeros para construir el indice vectorial y los segundos para la consulta de recuperacion en un pipeline de generacion aumentada.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de cada texto y aplicar clustering o umbrales de similitud para agrupar articulos, tickets o registros redundantes.
- Recomendacion basada en contenido: representar items (noticias, productos, titulos) y calcular vecinos cercanos para sugerir contenidos similares sin depender de etiquetas manuales.
- Clasificacion de texto mediante embeddings congelados: entrenar un clasificador ligero (regresion logistica o un MLP pequeno) sobre los vectores del modelo para tareas como enrutamiento de tickets o etiquetado de articulos.
- Deteccion de similitud y plagio en corpus bilingues: usar los vectores de oraciones en ingles y chino para localizar parrafos semanticamente equivalentes entre documentos.
- Servicio de embeddings en produccion via `text-embeddings-inference`: desplegar el modelo detras de un endpoint compatible con TEI para servir embeddings a varias aplicaciones de busqueda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye datos de evaluacion de recuperacion (MTEB, BEIR, MIRACL), ni de similitud semantica (STS), ni de dimension del vector resultante.

## Requisitos de hardware
- VRAM estimada para inferencia: con 595.776.512 parametros, el peso en precision FP16 ocupa aproximadamente 1,2 GB. En cuantizacion de 8 bits se situa en torno a 0,6 GB y en 4 bits alrededor de 0,3-0,4 GB. Son estimaciones tecnicas a partir del numero de parametros y el tamano del repositorio (1,2 GB), no datos oficiales del repositorio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre resulta suficiente para FP16; modelos como RTX 3060, RTX 4090, A10, L4, A100 o H100 son sobrados para uso productivo de embeddings a gran escala.
- Cabe con holgura en GPU de consumo, incluidas GPUs de gama media y gama entrada con 4 GB o mas.
- Opciones de despliegue: `sentence-transformers` (PyTorch), `text-embeddings-inference` (TEI), llama.cpp/Ollama en caso de disponer de conversion a GGUF, y frameworks de serving basados en Hugging Face transformers. Los tags del Hub mencionan TEI y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-embedding-0.6B | 595.776.512 | no disponible | en, zh | Apache-2.0 | Hugging Face (zooai/zen-embedding-0.6B) |
| zenlm/zen-embedding-0.6B (base canonico) | no especificado; mismo tamano nominal 0,6 B segun nombre | no disponible | en, zh (segun tags) | Apache-2.0 segun el repositorio | Hugging Face (modelo base) |
| Alternativas de embeddings de la familia Qwen3-Embedding | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La unica alternativa identificada en los datos aportados es el modelo canonico `zenlm/zen-embedding-0.6B`, del cual deriva mediante ajuste fino. No se han proporcionado detalles comparativos de terceros modelos de embeddings (como familias Qwen3-Embedding, BGE o E5), por lo que no se incluyen datos numericos de estas referencias.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos en la model card. Como modelo derivado de Qwen3 y entrenado presumiblemente con corpus en ingles y chino, puede heredar sesgos de esos datos.
- Riesgo de alucinacion: un modelo de embeddings no genera texto, por lo que no produce alucinaciones linguisticas; sin embargo, puede recuperar pasajes irrelevantes o sesgados si el indice vectorial o las consultas estan mal disenadas.
- Limitaciones de idioma: solo se declaran soporte para ingles y chino. Su uso en otros idiomas (espanol, por ejemplo) no esta garantizado.
- Limitacion de contexto: no se ha publicado la longitud maxima de secuencia, por lo que textos demasiado largos pueden truncarse sin advertencia conocida.
- Dimension del vector de salida: no especificada en la informacion disponible, dato necesario para dimensionar un indice vectorial.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion siempre que se conserven avisos de copyright y el archivo LICENSE/NOTICE del repositorio.
- Caveat de produccion: el repositorio es una edicion derivada ("Zoo Labs Foundation Edition") de un modelo canonico. Conviene validar que la edicion derivada mantiene las propiedades de recuperacion del modelo base antes de sustituirlo en produccion.
- Los benchmarks publicados estan ausentes; sin datos MTEB/BEIR no es posible justificar su eleccion frente a modelos alternativos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zooai/zen-embedding-0.6B
- Modelo base canonico: https://huggingface.co/zenlm/zen-embedding-0.6B
- Coleccion Zen Embedding (busqueda semantica): https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Plataforma de investigacion y evolucion federada: https://zoo.network
