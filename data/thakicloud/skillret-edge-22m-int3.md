# ThakiCloud/SKILLRET-Edge-22M-int3

## Resumen

SKILLRET-Edge-22M-int3 es un bi-encoder de 22,7 millones de parámetros desarrollado por ThakiCloud, especializado en recuperación de habilidades ("skill retrieval") para agentes de IA: dado un catálogo de habilidades descritas en lenguaje natural y una petición del usuario, selecciona la habilidad adecuada. Está destilado de `ThakiCloud/SKILLRET-Embedding-0.6B` y entrenado sobre el corpus `ThakiCloud/SKILLRET`, con arquitectura BERT y salida de embeddings L2-normalizados para búsqueda por similitud coseno.

El modelo es la variante cuantizada a 3 bit por peso (int3/g16) de la familia SKILLRET-Edge-22M. Sus pesos se almacenan empaquetados en un fichero de 14,2 MB y se cargan mediante un módulo personalizado (`skillret_lowbit.py`), lo que permite ejecutar la recuperación en CPU junto al agente sin depender de GPU. En el split de test de SkillRet (4.392 consultas / 6.006 habilidades) obtiene un NDCG@10 de 73,82, frente a 78,48 de su profesor de 0,6B y 75,26 de la versión fp16.

Su relevancia radica en dos aspectos: reduce el coste de almacenamiento y memoria de un embedder de recuperación en un factor de 3,2 respecto a fp16 con una pérdida de 1,44 puntos de NDCG@10, y está pensado para despliegues en dispositivo. La contrapartida es que es un modelo altamente especializado que no generaliza fuera del dominio de habilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bi-encoder, según tags de la model card) |
| Parametros totales | 22,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens anunciados en `tokenizer_config.json`; evaluado a 256 tokens (usar `max_length=256` con `truncation=True`) |
| Tipos de cuantizacion | int3 con grupo de 16 (g16) y 5,02 bits por peso contados sobre ficheros; variantes int4/g16 y fp16 del mismo modelo base |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model-int3-g16.bin` empaquetado + `model-side-fp16.safetensors` (69 kB); sin fichero en formato transformers en la raíz desde diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un bi-encoder de arquitectura BERT con 22,7 millones de parámetros, destilado del modelo `ThakiCloud/SKILLRET-Embedding-0.6B` (probablemente el "profesor" de 0,6B con 1.191,6 MB de tamaño en disco). Genera embeddings normalizados L2 para consultas y descripciones de habilidades, que se comparan por producto escalar. La cuantización a 3 bit por peso con grupo de 16 se aplica sobre los pesos del estudiante, con un cargador personalizado que mantiene los pesos empaquetados en memoria (14,2 MB) en lugar de descomprimirlos a fp32 (90,9 MB).

El entrenamiento emplea el dataset `ThakiCloud/SKILLRET` y destilación desde el modelo de 0,6B. La model card menciona dos experimentos descartados (destilación con profesor de 8B y minería de negativos duros) que en la corrección de noviembre de 2026 se marcan como no reverificados bajo el contrato de evaluación actual. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Como innovación práctica, la versión de diciembre de 2026 elimina la copia fp16 de la raíz y sustituye el flujo por un cargador de pesos empaquetados `skillret_lowbit.py`, lo que reduce la descarga por defecto de 46,2 MB a 15,0 MB con calidad equivalente (73,83 frente a 73,82 NDCG@10; similitud coseno ≥ 0,999999 entre embeddings).

## Capacidades

- Recuperación de habilidades por similitud semántica: codifica consultas en lenguaje natural y descripciones de habilidades en un mismo espacio vectorial.
- Extracción de características (`feature-extraction`): genera embeddings de texto L2-normalizados.
- Búsqueda en catálogos grandes: evaluación sobre 6.006 habilidades y 4.392 consultas.
- Ejecución en dispositivo: funciona en CPU, CUDA y Apple MPS; el cargador directo elige CPU por defecto.
- Codificación de consultas sin prefijo de instrucción (las consultas se codifican "bare"; existe un `query_prefix.json`).
- Compatibilidad con `sentence-transformers` (con `trust_remote_code=True`), `text-embeddings-inference` y endpoints compatibles.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Enrutado de habilidades en agentes locales: el agente recibe la petición del usuario, codifica la consulta y busca en su catálogo de habilidades la más relevante; el modelo cabe en CPU y solo ocupa 14,2 MB en memoria, por lo que puede ejecutarse junto al agente en dispositivos con recursos limitados.
- Asistentes de escritorio y aplicaciones de borde: al ser un bi-encoder de 22,7M y 5,02 bits por peso, se integra en aplicaciones de escritorio o móviles donde no hay GPU disponible, gestionando la selección de herramientas sin llamadas a la nube.
- Selección de herramientas en pipelines de automatización: dado un catálogo de habilidades descritas en texto (por ejemplo "convertir una hoja de cálculo en un gráfico"), el modelo devuelve la habilidad más afín para que un orquestador la ejecute.
- Recuperación dentro de un índice de 6.000 habilidades: el NDCG@10 de 73,82 en el split de test de SkillRet indica que la primera decena de resultados contiene habitualmente la habilidad correcta, adecuado para ranking inicial antes de un reordenamiento.
- Servicio de embeddings con Text Embeddings Inference: el tag `text-embeddings-inference` y la compatibilidad con endpoints permiten desplegarlo como servidor HTTP de embeddings para consultas de bajo volumen.
- Clasificación de intenciones por vecino más cercano: los embeddings normalizados permiten asignar una petición a una categoría de habilidad predefinida mediante similitud coseno frente a prototipos.
- Filtrado previo en catálogos de plugins o skills de agentes: reduce el número de candidatos que se pasan a un modelo mayor para la decisión final, con un coste de cómputo mínimo en CPU.

## Benchmarks y rendimiento

| Variante | Tamano en disco | NDCG@10 | Respecto al profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 45,4 MB | 75,26 ± 0,45 | 95,9% |
| int4 / g16 | 17,0 MB | 75,14 ± 0,45 | 95,7% |
| int3 / g16 (este modelo) | 14,2 MB | 73,82 ± 0,46 | 94,1% |

Resultados en corpus fuera de dominio (los propios datos de la model card): 16,90 en NFCorpus y 56,78 en SciFact, frente a aproximadamente 31-39 y 64-78 de embedders de propósito general de tamaño similar o menor.

## Requisitos de hardware

- Memoria: 14,2 MB de pesos en memoria con el cargador empaquetado; 90,9 MB si se expanden a fp32. El repo completo ocupa 0,1 GB y la descarga por defecto 15,0 MB.
- GPU: no requiere GPU; se ha verificado en CPU (Apple M4 Pro y pod Linux sobre nodo H200), Apple MPS (M4 Pro) y CUDA (NVIDIA H200 NVL, torch 2.11.0+cu130, únicamente para las variantes int4 y int3-g32 de la familia).
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración, al ser un modelo de 22,7M de parámetros en 3 bits.
- Despliegue: `sentence-transformers` con `trust_remote_code=True`, cargador directo `skillret_lowbit.py` (dependencias: `torch`, `tokenizers`, `safetensors`, `huggingface_hub`), y `text-embeddings-inference` / endpoints compatibles según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | NDCG@10 en SkillRet | Licencia |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M-int3 | 22,7M | 14,2 MB | 512 (evaluado a 256) | 73,82 | Apache 2.0 |
| SKILLRET-Edge-22M fp16 | 22,7M | 45,4 MB | 512 (evaluado a 256) | 75,26 | Apache 2.0 |
| SKILLRET-Edge-22M-int4/g16 | 22,7M | 17,0 MB | 512 (evaluado a 256) | 75,14 | Apache 2.0 |
| SKILLRET-Embedding-0.6B (profesor) | ~0,6B | 1191,6 MB | no disponible | 78,48 | no disponible |

Comparativa frente a embedders de propósito general: la model card indica que, en NFCorpus y SciFact, este modelo queda por debajo de modelos generales de tamaño similar o menor (16,90 y 56,78 frente a 31-39 y 64-78 aproximadamente). No se ofrecen nombres concretos de esos modelos comparables.

## Limitaciones y advertencias

- Especialización extrema: está entrenado y evaluado para recuperación de habilidades; la propia model card advierte que no generaliza y recomienda un embedder general para cualquier otro uso.
- Rendimiento fuera de dominio bajo: 16,90 en NFCorpus y 56,78 en SciFact, muy por debajo de embedders generales del mismo tamaño.
- Solo inglés: el campo `language` declara únicamente `en`.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero sí de recuperación incorrecta cuando la consulta se aleja del dominio de habilidades o supera los 256 tokens evaluados; la model card advierte de usar `max_length=256` porque `tokenizer_config.json` anuncia 512.
- Rotura de compatibilidad con el layout anterior: desde diciembre de 2026 la raíz no contiene pesos en formato transformers; `transformers.AutoModel.from_pretrained` falla con `OSError` y `SentenceTransformer(...)` sin `trust_remote_code=True` falla con `ModuleNotFoundError`. Para mantener el comportamiento antiguo hay que fijar la revisión `fp16-compat`.
- Requiere ejecutar código personalizado (`trust_remote_code=True`), lo que implica revisar `skillret_lowbit.py` antes de usarlo en entornos de producción.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin garantías; no se indican restricciones adicionales en la información disponible.
- Los datos de la corrección de noviembre de 2026 retiran afirmaciones de empate estadístico o ventaja no respaldadas por tests emparejados; los resultados de NDCG@10 incluyen intervalos de ±0,45-0,46, por lo que diferencias menores entre variantes no son significativas.
- No se ha verificado el recuento de parámetros ("Alcance del recuento de parámetros sin verificar"); el tamaño de 22,7M proviene de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M-int3
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Profesor (SKILLRET-Embedding-0.6B): https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Papers referenciados en los tags: arXiv 2605.05726 y arXiv 2609.16391 (sin URL directa en la información disponible)
