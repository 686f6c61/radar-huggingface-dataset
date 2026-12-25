# ThakiCloud/SKILLRET-Edge-109M-int3-g32

## Resumen
SKILLRET-Edge-109M-int3-g32 es un modelo bi-encoder de 109,5 millones de parámetros especializado en recuperación de habilidades (skill retrieval) para agentes. Lo desarrolla ThakiCloud y se distribuye como una destilación cuantizada del modelo docente ThakiCloud/SKILLRET-Embedding-0.6B, pensada para ejecutarse en CPU junto al propio agente.

El modelo resuelve un problema concreto: seleccionar, a partir de un catálogo de habilidades, la que corresponde a una petición formulada en lenguaje natural. Su relevancia inmediata reside en el formato de entrega: la versión principal del repositorio contiene únicamente los pesos empaquetados en 3 bits con cuantización por grupo de 32 (int3-g32), con una descarga medida de 55,7 MB y 54,9 MB de pesos en memoria. Frente a la copia fp16 anterior, el fichero es 4 veces menor a cambio de 2,08 puntos porcentuales de NDCG@10 (77,10 frente a 79,18).

Se evalúa sobre el split de test del conjunto ThakiCloud/SKILLRET (4.392 consultas y 6.006 habilidades) y obtiene un NDCG@10 de 77,10 ± 0,44, el 98,2 % del docente de 0,6B. El modelo está etiquetado solo para inglés y su comportamiento fuera del dominio de skill retrieval se degrada de forma severa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (custom_code, libreria sentence-transformers) |
| Parametros totales | 109,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en la configuracion evaluada; tokenizer_config.json anuncia 512 |
| Tipos de cuantizacion | int3 con grupos de 32 (int3-g32); variantes publicadas por el autor: int4/g16, int3/g16, fp16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | model-int3-g32.bin empaquetado (54,7 MB) + model-side-fp16.safetensors (257 kB); revisión fp16-compat: model.safetensors fp16 (219,0 MB) |

## Arquitectura y entrenamiento
Es un bi-encoder sobre backbone BERT con 109,5 millones de parámetros, entrenado por destilación desde el modelo docente ThakiCloud/SKILLRET-Embedding-0.6B (1.191,6 MB en disco). El objetivo de la destilación es la tarea de skill retrieval: codificar consultas en lenguaje natural y fichas de habilidad en un espacio vectorial compartido, con embeddings que se devuelven ya normalizados en L2. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del corpus ni el uso de RLHF o DPO.

La innovación técnica destacable está en el empaquetado de pesos y en su cargador: el repositorio incluye el módulo custom skillret_lowbit.py, que ejecuta directamente los pesos de 3 bits con grupo de 32 sin expandirlos a fp32 en memoria. El autor reporta una concordancia de embeddings con la copia fp16 de coseno ≥ 0,999999 y una calidad de recuperación prácticamente idéntica (77,11 NDCG@10 en lowbit frente a 77,10 en fp16) sobre el split de test. En noviembre de 2026 se corrigió la model card: dos filas de la sección de experimentos descartados (destilación con docente de 8B, minería de negativos duros) quedaron marcadas como no reverificadas bajo el contrato de evaluación actual, y se retiraron afirmaciones de empate estadístico o ventaja sin test pareado.

## Capacidades
- Generación de embeddings de texto para feature-extraction y retrieval: codifica consultas y documentos en vectores normalizados en L2.
- Skill retrieval para agentes: selecciona la habilidad adecuada de un catálogo de 6.006 entradas a partir de una petición en lenguaje natural.
- Consultas sin prefijo de instrucción: el autor indica explícitamente que las consultas se codifican bare (véase query_prefix.json).
- Ejecución on-device en CPU con el cargador empaquetado, sin GPU.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatible.
- No soporta tool calling, agentes multi-paso, visión ni audio: es un modelo de embeddings, no generativo.

## Casos de uso
- Enrutamiento de skills en agentes locales: el agente codifica la petición del usuario y la compara por producto escalar contra el catálogo de skills; con 54,9 MB de pesos en memoria puede convivir con el agente en el mismo portátil o servidor de CPU.
- Selección de herramientas en copilotos de escritorio: para aplicaciones que ofrecen decenas o cientos de acciones, el modelo elige la más relevante sin depender de servicios en la nube.
- Búsqueda semántica en catálogos de plugins o integraciones: cada plugin se indexa como documento (por ejemplo, "Chart Builder | turn tabular data into bar/line charts") y las consultas de usuarios se resuelven con un simple producto de matrices.
- Filtrado previo en pipelines RAG: recuperar primero una lista corta de skills candidatas y pasarlas a un LLM generativo, reduciendo el coste de inferencia del modelo grande.
- Despliegue en entornos con restricciones de memoria o sin GPU: el repositorio está recortado a 0,3 GB y la carga por defecto descarga 55,7 MB, lo que lo hace viable en contenedores pequeños y dispositivos edge.
- Evaluación offline de catálogos de habilidades: el autor publica el protocolo sobre el split de test de SKILLRET (4.392 consultas, 6.006 skills) con NDCG@10 como métrica principal, reutilizable para comparar catálogos propios con ese benchmark como referencia.

## Benchmarks y rendimiento

Evaluación del autor sobre el split de test de ThakiCloud/SKILLRET (4.392 consultas / 6.006 skills), métrica NDCG@10:

| Variante | Tamano en disco | NDCG@10 | vs docente |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (docente) | 1191,6 MB | 78,48 | — |
| fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9 % |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 | 100,9 % |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 | 99,4 % |
| int3 / g32 (esta version) | 54,7 MB | 77,10 ± 0,44 | 98,2 % |

Generalización fuera de dominio (dato del autor):

| Corpus | Este modelo | Embedders generales de tamano similar o menor |
|---|---|---|
| NFCorpus | 5,81 | ~31 a 39 |
| SciFact | 49,72 | ~64 a 78 |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K: el modelo es un bi-encoder de embeddings, no un modelo generativo.

## Requisitos de hardware
- VRAM: no requiere GPU; con el cargador empaquetado mantiene 54,9 MB de pesos en memoria. La carga en modo resident="fp32" consumiría 437,9 MB.
- Disco y descarga: 55,7 MB en una carga por defecto (medido sobre todos los ficheros del repositorio); la copia fp16 antigua supone 219,7 MB.
- GPU recomendadas: ninguna es necesaria. El autor ha verificado CUDA (nodo con H200), Apple MPS (Mac con M4 Pro) y CPU (Apple M4 Pro y pod Linux en el mismo nodo H200).
- Comportamiento en GPU de consumo: el modelo cabe holgadamente en cualquier RTX o Apple Silicon, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: sentence-transformers con trust_remote_code=True, el cargador directo skillret_lowbit.py (dependencias: torch, tokenizers, safetensors, huggingface_hub), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada; el autor separa las mediciones de latencia del docente de las del estudiante y no publica cifras concretas para este último.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 en SkillRet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M-int3-g32 | 109,5 M | 256 (evaluado) | 77,10 ± 0,44 | apache-2.0 | Hugging Face, ejecucion en CPU |
| SKILLRET-Edge-109M (base) | 109,5 M | no disponible | no disponible en la informacion | apache-2.0 (segun base) | Hugging Face |
| SKILLRET-Embedding-0.6B (docente) | no disponible | no disponible | 78,48 | no disponible en la informacion | Hugging Face, 1191,6 MB |
| Embedders generales de tamano similar | similar o menor | no disponible | NFCorpus ~31-39; SciFact ~64-78 | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo especializado que no generaliza: el autor advierte que fuera de SkillRet colapsa (NFCorpus 5,81; SciFact 49,72). Debe usarse solo para skill retrieval; para cualquier otra tarea corresponde un embedder general.
- Cambio incompatible en la raiz del repositorio (diciembre de 2026): sin trust_remote_code=True la carga falla con ModuleNotFoundError; AutoModel.from_pretrained falla con OSError porque ya no hay pesos en formato transformers. La revisión fp16-compat mantiene el comportamiento anterior.
- Truncado obligatorio: hay que tokenizar con truncation=True y max_length=256; el tokenizer_config.json anuncia 512 y usar ese valor por defecto altera los embeddings de entradas largas.
- Idioma: solo inglés; no hay declaración de soporte multilingüe.
- Consultas sin prefijo: añadir una instrucción de consulta no está respaldado por el protocolo evaluado y debe evitarse.
- Alucinación: el modelo no genera texto, por lo que el riesgo es de recuperación incorrecta (falsa habilidad) más que de contenido inventado.
- Licencia: apache-2.0, sin restricción conocida para uso comercial.
- Trazabilidad de resultados: la model card ha sufrido correcciones; dos experimentos negativos no están reverificados y se eliminaron afirmaciones sin test pareado. Conviene revisar la revisión exacta al reproducir cifras.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M-int3-g32
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog de ingenieria (ingles): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingenieria (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Papers citados en los tags: arxiv:2605.05726 y arxiv:2609.16391
