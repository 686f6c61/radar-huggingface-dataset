# xmuljc/ReasonBind-WeMM-2B

## Resumen
ReasonBind-WeMM-2B es un modelo de embeddings multimodal desarrollado por el usuario xmuljc, derivado mediante fine-tuning de tencent/WeMM-Embedding-2B. Resuelve un problema concreto: el enlazado condicional de atributos entre dos imagenes (por ejemplo, recuperar una prenda cuyo color coincida con una referencia y cuyo estilo coincida con otra) y la recuperacion de imagenes compuestas (composed image retrieval, CIR). Su arquitectura es un transformer multimodal tipo Qwen-VL (tag qwen3_5 en el Hub) con cerca de 2.720 millones de parametros, almacenado en safetensors y con un tamano de repositorio de 5,5 GB.

La propuesta tecnica se centra en un cuello de botella causal de atributos mediante dos tokens aprendidos solo en consulta ([COLOR] y [STYLE]) insertados antes del token de lectura final, junto con entrenamiento que combina invarianza contrafactual, negativos duros de nivel L1 y L3 y una programacion de tasa de aprendizaje coseno. Segun la model card, el modelo mejora la tarea externa CIRR val hasta un promedio del 81,37 %, un 2,56 % por encima de la base congelada (78,81 %), sin degradar tareas generales de CIR.

Es relevante porque ofrece una solucion especializada para recuperacion multimodal condicional en un rango de tamano (2B) desplegable en GPU de consumo y estaciones de trabajo, con una interfaz de embedding directa (feature-extraction) integrable en sistemas de busqueda visual o recomendacion de moda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen-VL (tag qwen3_5), con tokens de atributo [COLOR] y [STYLE] |
| Parametros totales | 2.720.813.888 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | wemm-base-license (campo license: other) |
| Formato de pesos | safetensors |
| Funcion principal | feature-extraction (embeddings multimodales imagen-texto) |
| Modelo base | tencent/WeMM-Embedding-2B |
| Tamano del repositorio | 5,5 GB |
| Libreria | transformers (con custom_code y trust_remote_code) |

## Arquitectura y entrenamiento
El modelo parte de tencent/WeMM-Embedding-2B, un transformer multimodal con tamano de 2.720 millones de parametros y tag qwen3_5, lo que indica una arquitectura basada en Qwen-VL con torre visual y codificador de lenguaje. El componente distintivo es un cuello de botella causal de atributos: para consultas con dos imagenes se insertan dos tokens aprendidos solo en consulta, [COLOR] y [STYLE], antes del token de lectura final. Estos tokens se destilaron fuera de linea a partir de prompts de atributo de imagen unica del WeMM-2B congelado ("What color is the garment?" y "What style is the garment?").

El entrenamiento combina lotes de pares contrafactuales con una funcion de invarianza contrafactual (L_CF), negativos duros explicitos de los niveles L1 (mismo color o mismo estilo) y L3, y una tasa de aprendizaje con programacion coseno. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni un proceso de RLHF o DPO; la model card no los detalla.

## Capacidades
- Generacion de embeddings multimodales de imagen unica e imagen-texto para recuperacion y similitud por producto escalar.
- Recuperacion de imagen compuesta (CIR): combina una imagen de referencia y una modificacion textual para encontrar candidatas.
- Enlazado condicional de atributos con dos imagenes: por ejemplo, color tomado de la primera y tipo de prenda o estilo tomado de la segunda, exigiendo que se cumplan ambas condiciones.
- Distincion de atributos concretos de moda (color y estilo) mediante los tokens [COLOR] y [STYLE].
- Aprendizaje sin olvido de tarea general de CIR, segun la model card, con mejora en CIRR val.
- Uso como codificador de features para busqueda vectorial y recomendacion, con procesamiento de lotes mediante padding y procesado de vision a patch de 16.
- Capacidades de generacion de texto, razonamiento, tool calling o agentes no disponibles en la informacion proporcionada.

## Casos de uso
- Busqueda visual de moda por atributo mixto: un usuario selecciona una prenda de referencia por color y otra por estilo, y el modelo genera un embedding condicional que recupera candidatas que cumplen ambas condiciones, gracias al cuello de botella [COLOR]/[STYLE].
- Recomendacion de productos en comercio electronico: se indexan imagenes de catalogo como vectores y se consultan con pares de imagenes y una instruccion textual para filtrar por tipo de prenda y color, devolviendo el top-k por producto escalar.
- Recuperacion de imagen compuesta en buscadores multimodal: se usa el modelo como re-ranker o recuperador denso cuando el usuario proporciona una imagen y una descripcion, con un indice ANN que explota los embeddings de 2,7B normalizados.
- Moderacion o cumplimiento de fichas de producto: verificacion de que la imagen de catalogo coincide con atributos declarados (color y estilo) comparando embeddings de referencia y candidata.
- Agrupacion y deduplicacion de imagenes por atributos: clustering de un catalogo mediante similitud coseno entre embeddings para detectar variantes de color o estilo equivalentes.
- Construccion de datasets de recuperacion multimodal: generacion de pares consulta-candidata con negativos duros L1/L3 para entrenar o evaluar otros sistemas de CIR.
- Integracion en pipelines de busqueda vectorial (FAISS, Milvus, Qdrant): el endpoint de embedding permite extraer vectores en bfloat16 y almacenarlos en indices aproximados para baja latencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| CIRR val Avg | 81,37 % | WeMM-Embedding-2B congelado: 78,81 % (+2,56 %) |

No se han publicado otros resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares, ya que es un modelo de embeddings y no de generacion).

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; por tamano de pesos (2.720.813.888 parametros), en bfloat16 se requieren aproximadamente 5,4 GB solo para pesos, mas overhead de activaciones y de la torre visual.
- En cuantizacion de 8 bits o 4 bits (no documentada por el autor) el peso descendaria aproximadamente a 2,7 GB o 1,4 GB respectivamente, aunque esos formatos no estan soportados explicitamente en la model card.
- GPU recomendadas: uso en bfloat16 con SDPA es viable en RTX 4090 (24 GB) y GPUs de 16-24 GB; para lotes grandes o procesado de multiples imagenes se recomienda A100 40 GB, H100 o L40S.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o equivalentes de 16-24 GB con bfloat16; en GPUs de 8-12 GB puede requerir cuantizacion no documentada o lotes muy pequenos.
- Opciones de despliegue: via transformers con trust_remote_code y attn_implementation="sdpa"; el tag endpoints_compatible sugiere despliegue en Hugging Face Inference Endpoints. No hay evidencia de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen del numero de imagenes por consulta y del hardware, y no se han publicado mediciones.
- Nota: el ejemplo de uso requiere el paquete qwen_vl_utils y torch con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReasonBind-WeMM-2B | 2,72 B | no disponible | CIRR val 81,37 % | wemm-base-license | Hugging Face (xmuljc/ReasonBind-WeMM-2B) |
| tencent/WeMM-Embedding-2B | ~2 B | no disponible | CIRR val 78,81 % | licencia de la base (no disponible en detalle) | Hugging Face |
| Otros modelos de CIR del mismo rango | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a su base congelada tencent/WeMM-Embedding-2B, con una mejora de 2,56 puntos en CIRR val Avg. No hay datos suficientes en la informacion proporcionada para comparar con otras familias de recuperacion multimodal.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al estar especializado en moda y atributos de color y estilo, puede tener un rendimiento menor en dominios fuera de ese ambito.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embedding, pero si una instruccion textual o un par de imagenes contradice los atributos reales, el embedding resultante puede no reflejar una prenda existente.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el modelo se entreno con prompts en ingles ("What color is the garment?"), por lo que el uso en castellano u otros idiomas no esta garantizado.
- Licencia: wemm-base-license (license: other); es necesario revisar los terminos de la licencia base de WeMM-Embedding-2B antes de cualquier uso comercial.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo no auditado procedente del repositorio; conviene revisarlo en un entorno seguro.
- Los tokens [COLOR] y [STYLE] son especificos de consultas de dos imagenes; en consultas de una sola imagen el comportamiento puede diferir del esperado.
- No hay datos publicados de cuantizacion, latencia o throughput, ni resultados de benchmarks fuera de CIRR val.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/xmuljc/ReasonBind-WeMM-2B
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
