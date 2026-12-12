# risorc/risorc-Bilge-embedding-1B-bnb-8bit

## Resumen

risorc-Bilge-embedding-1B-bnb-8bit es una cuantizacion no oficial en 8 bits del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM. Se trata de un modelo de representacion de texto (feature-extraction) que convierte fragmentos de texto en vectores densos de 2048 dimensiones, disenado para tareas de similitud semantica, recuperacion de informacion (RAG), clasificacion y clustering. No genera texto: su unica funcion es producir embeddings.

El modelo base es un transformer de estilo Llama de 16 capas y 1.268.434.944 parametros que opera con atencion bidireccional (cada token ve el texto completo), aplica mean pooling sobre todos los tokens y normaliza el resultado en L2. Soporta turco e ingles, con una ventana de entrada maxima de 8192 tokens. Esta version concreta aplica cuantizacion bitsandbytes 8-bit (LLM.int8) unicamente a las capas lineales, manteniendo la tabla de embeddings de tokens en bfloat16, lo que reduce el peso del repositorio a 1,56 GB frente a los 2,54 GB del BF16 original.

La relevancia de esta ficha radica en que documenta una alternativa de bajo consumo de VRAM (1,51 GB tras la carga) para desplegar un modelo de embeddings turco de calidad casi identica al original. El autor reporta una degradacion media de apenas +0,07 puntos en un conjunto de 11 tareas respecto a la referencia float32, lo que la hace util para entornos con GPU limitada. Advertencia importante: es una cuantizacion de la comunidad, no creada, probada ni respaldada por TUBITAK ni TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, 16 capas, atencion bidireccional |
| Parametros totales | 1.268.434.944 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada maxima |
| Tipos de cuantizacion | 8-bit bitsandbytes (LLM.int8) en capas lineales; tabla de tokens en bfloat16; existe tambien variante bnb-4bit |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | safetensors, cargable con sentence-transformers y transformers |
| Dimension del embedding | 2048 |
| Pooling | Mean pooling sobre todos los tokens (incluido el token inicial) |
| Normalizacion | L2 |
| Metrica de similitud | Similitud coseno |
| Tamano del repositorio | 1,56 GB |
| Requiere trust_remote_code | Si (incluye modeling_llama_bidirect.py) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con arquitectura de tipo Llama pero modificada para usar atencion bidireccional: a diferencia de un modelo causal, cada token atiende a todo el texto, lo que es el comportamiento adecuado para tareas de representacion. Tras el codificador, se aplica mean pooling sobre la secuencia completa de tokens (incluyendo el token especial de inicio) y una normalizacion L2 que produce el vector final de 2048 dimensiones. El repositorio incluye el archivo original modeling_llama_bidirect.py, por lo que es necesario cargar con trust_remote_code=True.

En cuanto al entrenamiento, la model card del autor de la cuantizacion no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original BILGEM-AI/Bilge-embedding-1B y no se incluyen en la informacion disponible. La innovacion tecnica de esta version concreta es la cuantizacion bitsandbytes 8-bit de las capas lineales, que reduce el peso a 1,56 GB manteniendo la tabla de embeddings en bfloat16. El autor senala que bitsandbytes ahorra memoria, no tiempo: el throughput por lotes es practicamente igual al del modelo BF16 sin cuantizar y una peticion individual es mas lenta.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones para similitud semantica y recuperacion.
- Recuperacion de informacion (retrieval) para pipelines RAG, con prompts de instruccion especificos para consultas.
- Clasificacion de textos y analisis de sentimiento mediante embeddings.
- Clustering de documentos por tema o contenido.
- Similitud de pares de frases y deteccion de implicacion textual (NLI).
- Soporte bilingue turco-ingles, con evaluacion especifica en tareas cruzadas en-tr.
- No soporta generacion de texto, tool calling, agentes ni modos de razonamiento: es exclusivamente un modelo de embeddings.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en turco: el modelo convierte consultas y documentos en vectores de 2048 dimensiones, permitiendo recuperar pasajes relevantes por similitud coseno. Adecuado por su evaluacion en XQuAD-tr (94,70) y Belebele-tr (93,36).
- Pipelines RAG sobre corpus turcos: se usa como codificador de recuperacion, aplicando el prompt de instruccion a las consultas y texto plano a los documentos, con contexto de hasta 8192 tokens para pasajes largos.
- Clasificacion de textos y analisis de sentimiento: genera embeddings que alimentan clasificadores ligeros; el modelo obtiene 85,67 en MovieSent y 70,56 en ProductSent.
- Clustering y organizacion de documentos: agrupa noticias, tickets o resenas por tema usando los embeddings normalizados; puntua 55,67 en la tarea de clustering SIB200.
- Deduplicacion y deteccion de near-duplicates: la similitud coseno sobre los vectores permite identificar textos casi identicos en grandes corpus.
- Busqueda bilingue turco-ingles: su evaluacion en STS17 en-tr (81,31) lo hace util para recuperacion entre ambos idiomas.
- Despliegue en entornos con VRAM limitada: al ocupar 1,51 GB tras la carga, cabe en GPUs de consumo y permite servir embeddings donde el BF16 original (unos 3 GB) no seria viable.

## Benchmarks y rendimiento

Resultados del autor sobre 11 tareas (media global). La referencia es el modelo float32; se comparan variantes de cuantizacion.

| Variante | Tamano (GB) | cos mean | top-1 | top-10 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 2,54 | 1 | 100 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original | 2,54 | 0,99997 | 99,0 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 (+0,11) |
| bnb-8bit (este repo) | 1,56 | 0,99947 | 96,1 | 96,3 | 79,40 | 74,50 | 81,94 | 75,41 | 55,67 | 75,13 (+0,07) |
| bnb-4bit | 1,09 | 0,98595 | 82,3 | 86,7 | 79,24 | 74,55 | 81,94 | 74,94 | 55,88 | 74,95 (-0,11) |

Desglose por tarea de las variantes relevantes:

| Variante | TurHistQuad | XQuAD-tr | Belebele-tr | STS22-tr | STS17 en-tr | XNLI-tr | MassiveIntent | MassiveScenario | MovieSent | ProductSent | SIB200 clust |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 50,18 | 94,80 | 93,43 | 67,78 | 81,30 | 81,93 | 70,78 | 74,68 | 85,64 | 70,56 | 54,57 |
| BF16 original | 50,23 | 94,84 | 93,40 | 67,78 | 81,25 | 81,91 | 70,81 | 74,65 | 85,64 | 70,62 | 55,73 |
| bnb-8bit | 50,13 | 94,70 | 93,36 | 67,70 | 81,31 | 81,94 | 70,81 | 74,61 | 85,67 | 70,56 | 55,67 |
| bnb-4bit | 49,54 | 94,74 | 93,45 | 68,06 | 81,04 | 81,94 | 70,69 | 74,31 | 84,97 | 69,79 | 55,88 |

Rendimiento medido en RTX 5090 (con otras cargas en la GPU, por lo que son cotas inferiores): 130 textos/s y 13.529 tokens/s en lotes de 1.000 pasajes (media de 104 tokens); el BF16 original alcanza 173 textos/s. En una peticion unica de 117 tokens: 85,1 ms frente a 16,3 ms del BF16.

## Requisitos de hardware

- VRAM tras la carga: 1,51 GB medidos en pico; los lotes requieren memoria adicional no medida.
- GPU requerida: NVIDIA con soporte de bitsandbytes; el autor probo en RTX 5090. Cabe en GPUs de consumo con al menos unos 2-3 GB de VRAM libre.
- El modelo BF16 original necesita aproximadamente 3 GB de VRAM; si se dispone de esa memoria, el autor recomienda el original por su menor latencia.
- Software: bitsandbytes, accelerate, transformers (probado con 5.15 y 5.27; no probado con 4.x) y trust_remote_code=True.
- Opciones de despliegue: sentence-transformers y transformers directamente; el repositorio esta etiquetado como compatible con text-embeddings-inference y endpoints. No se indica soporte de llama.cpp ni Ollama.
- Latencia y throughput: 85,1 ms por texto de 117 tokens; 130 textos/s y 13.529 tokens/s en lotes (cotas inferiores en RTX 5090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Notas |
|---|---:|---:|---:|---|---|---|
| risorc-Bilge-embedding-1B-bnb-8bit | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | Cuantizacion 8-bit no oficial; 1,56 GB; media 75,13 |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | Original; 2,54 GB; media 75,17; menor latencia |
| bnb-4bit (misma familia) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | 1,09 GB; media 74,95; mayor degradacion en top-1 |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion no oficial: no fue creada, probada ni respaldada por TUBITAK ni TUBITAK BILGEM; los pesos se convirtieron y cuantizaron sin entrenamiento ni ajuste adicional.
- Solo turco e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un modelo de embeddings: no genera texto, no soporta tool calling ni agentes; usarlo para generacion no es posible.
- Requiere aplicar prompts de instruccion especificos a las consultas; los documentos deben codificarse como texto plano. Usar prompt_name="document" anade un espacio inicial y desplaza las similitudes hasta 0,01.
- La cuantizacion 8-bit degrada ligeramente la calidad (cos mean 0,99947, top-1 96,1 frente a 99,0 del BF16) y aumenta la latencia en peticiones individuales.
- Riesgo de alucinacion no aplica directamente por no generar texto, pero los embeddings pueden producir similitudes enganosas en dominios fuera de su distribucion de entrenamiento.
- Licencia bilge-community-1.0: es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial, ya que la informacion disponible no detalla sus terminos.
- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento original.
- Dependencia de trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene auditar modeling_llama_bidirect.py antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-bnb-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Sitio del autor de la cuantizacion: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
