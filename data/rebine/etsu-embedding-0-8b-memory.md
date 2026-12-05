# Rebine/Etsu-Embedding-0.8B-Memory

## Resumen

Etsu-Embedding-0.8B-Memory es un modelo de embeddings de texto desarrollado por Rebine, obtenido por ajuste fino supervisado del modelo base Qwen/Qwen3.5-0.8B-Base. Su propósito es la recuperación semántica de memoria de agentes: convertir consultas y fragmentos de memoria heterogéneos (configuraciones, resúmenes de sesión, registros, personajes) en un espacio vectorial común de 1024 dimensiones. Es la variante especializada en dominio de la familia Etsu, hermana de Rebine/Etsu-Embedding-0.8B, con la que comparte arquitectura y protocolo de codificación pero difiere en corpus y receta de entrenamiento.

El modelo cuenta con 752.393.024 parámetros y una ventana de contexto de 2048 tokens, suficiente para fragmentos de memoria y consultas cortas, pero no para documentos largos. Emplea la arquitectura híbrida de Qwen3.5 (24 capas, 18 de atención lineal y 6 de atención completa), pooling de último token y normalización L2, con soporte de truncamiento Matryoshka en 128, 256, 512, 768 y 1024 dimensiones.

Es relevante ahora porque cubre un nicho poco atendido: la recuperación de memoria persistente en sistemas de agentes, con soporte bilingüe chino-inglés y licencia Apache-2.0 que permite uso comercial. Su tamaño reducido (1,5 GB en BF16) facilita el despliegue en infraestructura modesta frente a modelos de embeddings de 7B u 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (18 capas de atención lineal + 6 de atención completa) |
| Parametros totales | 752.393.024 (752M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (entrenado en BF16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base, un transformer híbrido con 24 capas en el que 18 usan atención lineal y 6 atención completa, tamaño oculto de 1024, tamaño intermedio de 3584 y vocabulario de 248.320 tokens. La salida de embeddings se obtiene por pooling del último token no de relleno (último token de `attention_mask`), se recorta a 1024 dimensiones y se normaliza con L2. El ajuste se realizó en precisión BF16.

El entrenamiento empleó InfoNCE multi-positivo con caché de gradientes, documentos en doble forma y Matryoshka Representation Learning (MRL), según el código público en github.com/rebinelee/qwen35-embedding-finetune (Apache-2.0). El corpus de ajuste fue un snapshot de 7.275 fragmentos de un almacén de memoria de agente, ampliado con 663 fragmentos nuevos de octubre de 2026 solo para la evaluación `golden_v3`, hasta un total de 7.938 fragmentos tras eliminar 110 duplicados exactos. Los fragmentos se agruparon con KMeans (k=20) sobre embeddings de Qwen3-Embedding-0.6B y se consolidaron en seis dominios: configuración y operaciones de agentes (3.050 fragmentos), memoria y ensueño (1.715), rol y persona (1.181), charla y registros (827), y otros dos dominios no detallados en la información disponible. El corpus de entrenamiento y el arnés de evaluación no son públicos.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline `feature-extraction`).
- Recuperación de memoria de agentes: fragmentos de sesión, resúmenes, configuraciones y registros.
- Recuperación bilingüe chino-inglés con consultas cortas por palabra clave y preguntas en lenguaje natural.
- Soporte de dimensiones MRL (128, 256, 512, 768, 1024) para equilibrar coste y precisión en índices vectoriales.
- Protocolo de consulta con prefijo de instrucción (`Instruct: Given a query, retrieve relevant passages that answer the query\nQuery: {query}`) y pasajes sin prefijo.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Memoria persistente de agentes conversacionales: el modelo indexa resúmenes de sesión y fragmentos de memoria y recupera los pasajes relevantes ante una consulta del agente; su entrenamiento específico en este dominio lo hace adecuado frente a embeddings genéricos.
- Bases de conocimiento personales: indexación de notas y documentación técnica en chino e inglés con búsqueda semántica sobre 2048 tokens por fragmento.
- Archivos de conversación: recuperación de turnos previos relevantes en asistentes de atención al cliente, con consultas cortas o preguntas naturales.
- Documentación técnica interna: búsqueda sobre manuales de configuración de modelos, pasarelas de API y despliegue local de embeddings, dominio presente en el corpus de entrenamiento.
- Sistemas de rol y persona: recuperación de fichas de personaje y ajustes de compañero virtual en aplicaciones de role-play.
- Deduplicación y agrupación semántica: uso de los embeddings para detectar fragmentos duplicados o casi duplicados en almacenes de memoria, como se hizo en la construcción del corpus (110 duplicados exactos eliminados).
- Búsqueda con presupuesto de almacenamiento ajustado: el truncamiento MRL a 128 dimensiones reduce el tamaño del índice vectorial a una octava parte manteniendo la misma interfaz de codificación.

## Benchmarks y rendimiento

La model card menciona una evaluación `golden_v3` con consultas por dominio (56 consultas nuevas en configuración y operaciones, 11 en memoria y ensueño, 9 en rol y persona, 21 en charla y registros, entre otras), pero no publica los resultados numéricos en la información disponible. Tampoco se incluyen resultados de MMLU, HumanEval, GSM8K ni de benchmarks de recuperación estándar (MTEB, C-MTEB).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en BF16 para los pesos; en FP16 similar. Con cuantización a 8 bits cabría en torno a 0,8 GB y a 4 bits en torno a 0,4 GB, aunque el autor no documenta pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en BF16; A100, H100 o L40S para indexación por lotes a gran escala.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con el código de codificación de la model card (pooling manual y prefijo de consulta); no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que no es un paquete `sentence-transformers` con wrapper de pooling incorporado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---|---|---|---|---|
| Etsu-Embedding-0.8B-Memory | 752M | 2048 | 1024 (MRL 128-1024) | Apache-2.0 | Memoria de agentes, zh/en |
| Etsu-Embedding-0.8B | 752M (mismo base) | 2048 | 1024 (MRL) | Apache-2.0 | Memoria conversacional y de contexto largo (LoCoMo en/zh) |
| Qwen3-Embedding-0.6B | no disponible en la información | no disponible | no disponible | no disponible | Embeddings generales; usado para agrupar el corpus de entrenamiento |

El autor indica que esta variante es más fuerte en el dominio objetivo y en las 8 tareas de recuperación en chino, mientras que la versión anterior rinde mejor en recuperación de memoria conversacional y de contexto largo (LoCoMo en/zh). No se dispone de cifras comparativas publicadas.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens: no apto para documentos largos ni para recuperación sobre pasajes extensos sin troceado previo.
- Solo chino e inglés; no se documenta soporte de castellano ni de otros idiomas.
- Especialización estrecha: el ajuste se hizo sobre un corpus privado de memoria de agentes, por lo que el rendimiento fuera de ese dominio puede degradarse frente a embeddings generalistas.
- Riesgo de alucinación no aplicable a la generación, pero sí de recuperaciones irrelevantes si los fragmentos indexados no se trocean según el protocolo previsto.
- Requiere implementar manualmente el pooling de último token, el prefijo de consulta y el relleno por la derecha; usar relleno por la izquierda produce embeddings incorrectos.
- El corpus de entrenamiento y el arnés de evaluación son privados, lo que dificulta la reproducibilidad completa de los resultados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-0.8B-Base enlazada en la model card.
- No se han publicado datos de sesgo; al derivar de un modelo base entrenado mayoritariamente en chino e inglés, es esperable un sesgo hacia esos contextos culturales y lingüísticos.
- Sin pesos cuantizados oficiales ni integración documentada en frameworks de servicio de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rebine/Etsu-Embedding-0.8B-Memory
- Modelo hermano: https://huggingface.co/Rebine/Etsu-Embedding-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE
- Código de entrenamiento: https://github.com/rebinelee/qwen35-embedding-finetune
- Traducción al chino de la model card: https://cks114.top/index.php/archives/253/
