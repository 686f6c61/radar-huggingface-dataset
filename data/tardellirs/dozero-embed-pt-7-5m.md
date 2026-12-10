# tardellirs/DoZero-Embed-PT-7.5M

## Resumen

DoZero-Embed-PT-7.5M es un modelo de embeddings para portugues (con enfasis en portugues de Brasil) desarrollado por tardellirs bajo el proyecto DoZero. Se trata de un encoder entrenado desde cero, sin pesos preentrenados, con tan solo 7,5 millones de parametros y una arquitectura propia denominada modernbert_hash_moe_hybrid. Su proposito es generar representaciones vectoriales de textos para tareas de recuperacion de informacion, similitud semantica, clasificacion y deduplicacion, ofreciendo dos vistas desde un mismo checkpoint: una multi-vector tipo ColBERT (MaxSim) para busqueda y reranking, y otra de vector unico de 256 dimensiones para bases de datos vectoriales clasicas.

El modelo destaca por su eficiencia extrema: con 7,5 millones de parametros totales y unos 4 millones activos por token gracias a un esquema de mezcla de expertos, alcanza 50,0 en el benchmark MTEB-BR, superando a modelos mucho mayores como multilingual-e5-small (118M, 50,7 en recuperacion multi-vector). Se entreno mediante destilacion a partir de Qwen3-Embedding-8B y utiliza un tokenizador portugues de 16k tokens.

Es relevante ahora porque demuestra que es posible obtener calidad de busqueda competitiva con modelos minusculos entrenados desde cero para un idioma concreto, reduciendo drasticamente los requisitos de computo y permitiendo despliegues en CPU. La version 7.5M es la insignia de la familia DoZero, que tambien incluye variantes de 1.5M y 37.5M parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert_hash_moe_hybrid (encoder transformer con mezcla de expertos y hashing) |
| Parametros totales | 7.544.704 |
| Parametros activos | ~4M por token (MoE) |
| Longitud de contexto | 512 tokens para documentos; consultas expandidas a 32 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada modernbert_hash_moe_hybrid, con 6 capas y dimension oculta de 256. Incorpora un esquema de mezcla de expertos con hashing que activa aproximadamente 4 millones de parametros por token de los 7,5 millones totales, lo que reduce el coste computacional en inferencia. El encoder genera dos tipos de salida: representaciones multi-vector de 128 dimensiones por token (para late interaction tipo ColBERT con MaxSim) y una representacion de vector unico de 256 dimensiones mediante mean pooling.

El entrenamiento se realizo desde cero (inicializacion aleatoria, sin pesos preentrenados) con un tokenizador portugues de 16k tokens. Se utilizo destilacion a partir de Qwen3-Embedding-8B, empleando los datasets DoZero-Distill-PT y DoZero-Queries-PT (consultas sinteticas), ademas de FineWeb-2 y ExtraGLUE. Las consultas reciben el prefijo `[Q] ` y los documentos `[D] `. No se especifica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Recuperacion multi-vector con late interaction (MaxSim/ColBERT) para busqueda y reranking.
- Representacion de vector unico de 256 dimensiones para clasificacion, clustering, deduplicacion y bases de datos vectoriales.
- Soporte de busqueda semantica mediante la libreria `dozero` y sentence-transformers (MultiVectorEncoder, version >= 6).
- Compatibilidad con PyLate para modelos ColBERT.
- Capacidades multilingues limitadas al portugues (pt y pt-BR).
- No se menciona soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en portugues: el modelo puede indexar documentos y recuperar pasajes relevantes mediante MaxSim con 512 tokens de contexto por documento, adecuado para motores de busqueda en aplicaciones brasileiras.
- RAG (generacion aumentada por recuperacion) en portugues: al generar embeddings multi-vector de alta calidad con solo 7,5M de parametros, puede integrarse en pipelines de RAG que corren en CPU sin GPU dedicada.
- Deduplicacion de textos: la vista de vector unico de 256 dimensiones permite comparar rapidamente documentos y eliminar duplicados en grandes corpus portugueses.
- Clasificacion de textos: los embeddings de vector unico sirven como entrada para clasificadores ligeros en tareas como analisis de sentimiento o categorizacion de noticias en pt-BR.
- Reranking de resultados: la vista multi-vector permite reordenar candidatos recuperados por un primer estadio de busqueda, mejorando la precision en sistemas de recuperacion.
- Atencion al cliente automatizada: el modelo puede gestionar la recuperacion de respuestas relevantes en bases de conocimiento en portugues con baja latencia (~8,5 ms por consulta en 4 nucleos de CPU).
- Despliegue en entornos con recursos limitados: al caber en CPU y requerir minimo espacio (repo de 0,1 GB), es adecuado para dispositivos edge o servicios con presupuesto de computo restringido.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MTEB-BR (modelo unico, MaxSim en busqueda) | 50,0 |
| MTEB-BR (solo vector unico) | 48,7 |
| Recuperacion multi-vector nDCG@10 en MTEB-BR | 51,2 |

Comparativa de la familia DoZero en MTEB-BR:

| Modelo | Parametros | MTEB-BR | Solo vector unico | Pasajes/s en CPU |
|---|---|---|---|---|
| DoZero-Embed-PT-1.5M | 1,5M | 48,6 | 46,0 | 390 |
| DoZero-Embed-PT-7.5M | 7,5M | 50,0 | 48,7 | 80 |
| DoZero-Embed-PT-37.5M | 37,5M | 51,1 | 49,2 | 30 |
| multilingual-e5-small | 118M | 50,7 (recuperacion) | no disponible | 22 |

Mediciones en AMD EPYC 7B12, 4 nucleos, PyTorch 2.15 fp32 via sentence-transformers, pasajes de ~130 tokens, batch 32.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo completo ocupa ~0,1 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder), PyLate, paquete `dozero`, ONNX Runtime, llama.cpp no aplica (no es modelo generativo).
- Latencia y throughput: ~80 pasajes/s en 4 nucleos de CPU; ~8,5 ms por consulta; multilingual-e5-small logra 22 pasajes/s en la misma maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-7.5M | 7,5M | 512 tokens (docs) | 50,0 | Apache-2.0 | Hugging Face |
| multilingual-e5-small | 118M | 512 tokens | 50,7 (recuperacion) | MIT | Hugging Face |
| DoZero-Embed-PT-37.5M | 37,5M | no disponible | 51,1 | Apache-2.0 | Hugging Face |
| DoZero-Embed-PT-1.5M | 1,5M | no disponible | 48,6 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente para portugues; no soporta otros idiomas de forma fiable.
- Al ser un modelo minusculo (7,5M), su capacidad de representacion es limitada frente a modelos mayores en tareas complejas.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero puede producir embeddings de baja calidad en dominios muy especializados.
- La longitud de contexto para documentos esta limitada a 512 tokens; textos mas largos deben truncarse o dividirse.
- Las consultas se expanden a 32 tokens, lo que puede limitar consultas muy largas.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los datasets de destilacion (Qwen3-Embedding-8B) para uso comercial.
- El modelo de 37.5M es una research preview; la version 7.5M es la insignia estable.
- No se han publicado datos sobre sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- Paper: https://arxiv.org/abs/2612.13444
- Demo: https://huggingface.co/spaces/tardellirs/DoZero
- Codigo: https://github.com/tardellirs/dozero-embed
- Datos de destilacion: https://huggingface.co/datasets/tardellirs/DoZero-Distill-PT
- Consultas sinteticas: https://huggingface.co/datasets/tardellirs/DoZero-Queries-PT
- Leaderboard MTEB-BR: https://huggingface.co/spaces/MTEB-BR/leaderboard
- Modelo 1.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Modelo 37.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-37.5M
- PyLate: https://github.com/lightonai/pylate
