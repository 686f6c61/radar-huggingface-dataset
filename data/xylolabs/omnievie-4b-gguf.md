# Xylolabs/OmniEVIE-4B-GGUF

## Resumen
OmniEVIE-4B es un modelo de retrieval multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab, disenado para tareas de recuperacion de informacion sobre texto, imagenes y documentos. Se construye sobre una arquitectura Qwen3.5 con capas de atencion bidireccional completa, una proyeccion Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y una compuerta aprendida de saliencia de consulta (`query_gate.safetensors`). El checkpoint unico soporta dos modos de recuperacion: un modo Full que retiene todos los tokens a 2048 dimensiones sin comprimir (60.68 en la metrica de evaluacion) y un modo comprimido.

La ficha que nos ocupa, `Xylolabs/OmniEVIE-4B-GGUF`, es la cuantizacion en formato GGUF del modelo base `tencent/OmniEVIE-4B` realizada por Xylolabs, pensada para ejecutarse en llama.cpp mediante una rama especifica del repositorio. Los pesos principales pesan 4,49 GB en Q8_0, frente a los 9,09 GB del modelo BF16 original, manteniendo un rendimiento practicamente identico (80,01 frente a 80,03 en ViDoRe V3 computer science).

El modelo es relevante porque demuestra que un modelo de retrieval multimodal de 4,5B de parametros puede igualar o superar a modelos el doble de grandes en precision a nivel de token y, al mismo tiempo, desplegarse en una GPU consumer de 8 GB con contexto de 32K, lo que abre la puerta a recuperacion multimillonaria en entornos acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con capas de atencion bidireccional completa, multi-vector, interaccion tardia (late-interaction) |
| Parametros totales | 4.210.996.224 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible de forma explicita; el autor indica soporte de 32K en Q8_0 |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (pesos principales), mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribucion en NOTICE.txt) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors BF16/FP32 |
| Dimension del embedding | 2048 valores float32 normalizados por token |
| Tamano de pesos | Q4_K_S 2,57 GB; Q4_K_M 2,74 GB; Q5_K_M 3,10 GB; Q6_K 3,47 GB; Q8_0 4,49 GB |
| Proyector de vision | mmproj Q8_0 0,37 GB; mmproj BF16 0,68 GB |
| Descargas | 10.238 (a fecha de la ficha) |

## Arquitectura y entrenamiento
OmniEVIE-4B es un modelo de retrieval multimodal multi-vector con interaccion tardia: en lugar de producir un unico embedding por documento, emite un vector de 2048 dimensiones normalizado por cada token. La puntuacion entre consulta y documento se obtiene mediante MaxSim, esto es, la suma sobre cada token de consulta de la similitud coseno maxima contra los tokens del documento. Esta formulacion permite capturar detalles finos que se pierden en embeddings agregados: una celda concreta de una tabla densa, un gesto breve en un video o una clausula enterrada entre paginas.

La innovacion clave es una compuerta de saliencia de consulta aprendida (`query_gate.safetensors`) junto con una proyeccion Prefix-MRL y clustering espacio-temporal Ward (ST-HAC), que permiten un checkpoint unico con dos modos: uno Full, que conserva todos los tokens a 2048D sin comprimir, y uno comprimido para reducir coste de almacenamiento en conjuntos a escala masiva. Sobre el entrenamiento, la informacion disponible no detalla numero de tokens, composicion del dataset ni si hubo refinamiento con RLHF o DPO. La arquitectura parte de Qwen3.5 con capas de atencion bidireccional completa, lo que se aparta del patron causal habitual de los modelos generativos y es coherente con el proposito de codificacion de texto, imagen y documento bajo el pipeline de feature-extraction.

## Capacidades
- Recuperacion multimodal de texto, imagen y documento paginado (PDF y pagina escaneada).
- Emision de embeddings multi-vector de 2048 dimensiones por token para MaxSim (interaccion tardia).
- Busqueda a escala millonaria con rendimiento relevante en ViDoRe V3 y MSCOCO t2i.
- Recuperacion dentro de documentos con estructura densa: tablas, figuras, pies de foto y texto mixto.
- Interaccion tardia en ranking: puntuacion directa entre consulta y documento sin agregar los vectores en un unico embedding.
- Compatibilidad con el stack de llama.cpp mediante la rama `omnievie` (el llama.cpp estandar falla por un error de recuento de tensores).
- Endpoint compatibles segun los tags del Hub (`endpoints_compatible`).
- Flujo conversacional (`conversational`) para formateo con `chat_template.jinja`, con marcador `<__media__>` para imagenes.
- No se describe modo de pensamiento, generacion de codigo generativo ni function calling en la informacion disponible.

## Casos de uso
- Recuperacion en corpus tecnico con tablas: el modelo puede indexar paginas de documentacion con tablas densas y devolver fragmentos precisos usando MaxSim sobre los tokens de cada pagina, algo que un embedding unico por documento pierde al agregar informacion.
- Busqueda visual sobre screenshots y paginas web: con el proyector de vision `mmproj-OmniEVIE-4B-Q8_0.gguf` de 0,37 GB se pueden embeber capturas de interfaz o paginas renderizadas y consultarlas con texto en lenguaje natural.
- Compliance y revision de contratos: la interaccion tardia permite localizar clausulas enterradas a lo largo de documentos extensos de varias paginas sin depender de un embedding unico por documento.
- Indexacion en un almacen vectorial multimillonario: el checkpoint permite pasar de un almacen de 9 GB a uno de 2,5-4,5 GB por copia manteniendo nDCG@10 en el entorno de 79-80 en ViDoRe V3, con ahorros significativos de almacenamiento y ancho de banda.
- Despliegue en edge o estacion local: con el Q8_0 (4,49 GB) se puede ejecutar en una GPU de 8 GB con contexto de 32K, lo que permite recuperacion multimodal en portatiles con RTX 3060/4060 o similares.
- Prototipado de retrieval agente: el modelo base en BF16 mantiene el primer puesto en la categoria Agent de MMEB (54,14), por lo que puede servir como componente de recuperacion en agentes que resuelven tareas multi-paso.
- Recuperacion sobre inventarios de imagenes: con hit@1 alrededor de 80 en MSCOCO t2i, el modelo funciona para consultas texto-a-imagen en catalogos medianos y grandes.
- Integracion en pipelines de datos para QA sobre biblioteca tecnica: combinando consulta en lenguaje natural con paginas economicas, se reduce el coste de recuperacion frente a evaluar documentos completos con un LLM grande.

## Benchmarks y rendimiento

| GGUF | Pesos | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Query cosine | Page cosine |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |
| Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Tencent BF16 (referencia) | 9,09 GB | 80,03 | no disponible | no disponible | no disponible | no disponible |

Los resultados muestran una degradacion minima entre Q4_K_S y Q8_0: 0,45 puntos de nDCG@10 a cambio de un 43% menos de memoria. La metrica de similitud coseno frente al modelo FP32 de Tencent es especialmente alta en consultas (0,9960 en Q8_0) y algo menor en paginas (0,9202 en Q4_K_S, 0,9706 en Q8_0), lo que sugiere que la calidad de vectorizacion de documento es mas sensible a la cuantizacion. El modelo base declara el primer puesto en el MMEB-Leaderboard excluyendo audio (190 tareas), incluidas las categorias Visual Doc (84,70), Text (52,97) y Agent (54,14).

## Requisitos de hardware
- VRAM estimada en Q8_0: 4,49 GB de pesos principales mas 0,37 GB del proyector de vision Q8_0, en torno a 5 GB antes de espacio para KV cache y contexto.
- El autor indica que Q8_0 cabe en una GPU de 8 GB con contexto de 32K.
- Q4_K_S ocupa 2,57 GB, por lo que puede ejecutarse en GPUs de 4-6 GB con proyector de vision activado.
- Recomendaciones de GPU: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A10, L4, L40S, A100 y H100; no requiere GPU de datacenter para Q8_0.
- Cabe en GPU consumer; incluso en GPUs integradas con 8-16 GB de memoria compartida puede ejecutarse en Q4_K_S con contexto reducido.
- Despliegue: llama.cpp en la rama `omnievie` del repositorio de Xylolabs (commit `1f190c83`), binario `llama-mtmd-embedding`; el llama.cpp estandar no funciona por un error de recuento de tensores.
- Otros motores compatibles con GGUF (llama.cpp derivatives) no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles. El claim del proyecto es "milliseconds at million scale", pero no se aportan cifras concretas de latencia ni peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B GGUF Q8_0 | 4,5B | 32K en 8 GB | ViDoRe V3 CS 80,01 | Apache 2.0 | GGUF en llama.cpp (rama `omnievie`) |
| OmniEVIE-4B BF16 | 4,5B | no disponible | ViDoRe V3 CS 80,03 | Apache 2.0 | safetensors, HF |
| Modelos multimodales de retrieval de ~2-3B | 2-3B | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos con otros modelos de retrieval multimodal multi-vector en la informacion suministrada, por lo que la comparativa se limita a las dos variantes del propio OmniEVIE-4B. El modelo base afirma liderar el MMEB-Leaderboard (excluyendo audio) en 190 tareas, pero no se aporta la tabla completa de competidores.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen3.5 y de datos de entrenamiento multimodal no publicados, cabe esperar sesgos propios de corpus web y visuales no auditados.
- Riesgo de alucinacion: el modelo es de embedding y recuperacion, no generativo; el riesgo no es de generacion de texto libre, sino de falsos positivos en ranking (devolver documentos plausiblemente similares pero no relevantes), especialmente con Q4_K_S donde la similitud coseno de paginas baja a 0,9202.
- La cuantizacion afecta mas a los vectores de documento que a los de consulta: Q4_K_S reduce la similitud coseno de pagina en un 7,8% frente a FP32; para corpus muy sensibles al recall de documento puede convenir Q5_K_M o Q8_0.
- Dependencia de fork: el llama.cpp estandar falla por un error de recuento de tensores; es necesario compilar la rama `omnievie` en el commit `1f190c83`. Esto implica mantenimiento manual contra upstream y riesgo de rotura ante actualizaciones.
- Requiere seguir `chat_template.jinja` y colocar `<__media__>` en la posicion exacta de la imagen; un formateo incorrecto degrada las representaciones.
- Requiere el proyector de vision separado (`mmproj-*`), lo que anade 0,37 GB (Q8_0) o 0,68 GB (BF16) y un paso de preprocesado adicional.
- Idiomas soportados: no disponibles; no se puede asumir cobertura de espanol u otros idiomas distintos del ingles sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero exige mantener el archivo NOTICE con atribucion; conviene revisar NOTICE.txt antes de distribuir productos derivados.
- El claim "milliseconds at million scale" no viene acompanado de cifras reproducibles de latencia o throughput; debe validarse en el entorno concreto antes de comprometerse a SLA.
- Es un modelo de embedding/retrieval, no de chat generativo: no genera respuestas, no hace tool calling y no debe usarse para tareas de razonamiento generativo, aun cuando los tags del Hub incluyan `conversational`.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-gguf/
- Repositorio fork de llama.cpp: https://github.com/XylolabsInc/llama.cpp/tree/omnievie (commit `1f190c83`)
- Repositorio original de Tencent: https://github.com/Tencent/OmniEVIE
- Paper: https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- BMENCHMARKS detallado: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/BENCHMARKS.md
- Papers with Code MMEB-v3: https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50841
- Papers with Code ViDoRe V3: https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50842
