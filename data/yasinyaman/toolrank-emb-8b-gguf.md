# yasinyaman/toolrank-emb-8b-GGUF

## Resumen

toolrank-emb-8b-GGUF es la distribucion en formato GGUF del modelo de embeddings callbus-emb-8b v0.2, desarrollado por yasinyaman. Se trata de un modelo especializado en recuperacion de herramientas (tool retrieval) para agentes basados en MCP (Model Context Protocol) y function calling. El modelo convierte tanto la peticion de un agente como la documentacion de cada herramienta disponible en vectores, de modo que las herramientas mas cercanas a la peticion quedan primeras en el ranking.

El modelo parte de Qwen3-Embedding-8B (licencia Apache-2.0) y le incorpora un LoRA entrenado especificamente para la tarea de recuperacion de herramientas. La version GGUF permite ejecutar este backbone de 8.188.515.328 parametros en hardware sin GPU de datacenter, mediante llama.cpp u Ollama, manteniendo los mismos pesos, instruccion y formato de texto que la version bf16.

Es relevante ahora porque resuelve el problema de seleccionar la herramienta correcta entre catalogos grandes (hasta 44.453 herramientas en ToolRet) sin necesidad de infraestructura dedicada, con una ventana de contexto de 8192 tokens y dos cuantizaciones publicadas (Q4_K_M y Q8_0) que igualan o superan ligeramente al modelo bf16 en varias metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base Qwen3-Embedding-8B con LoRA fusionado) |
| Parametros totales | 8.188.515.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q4_K_M (5,03 GB) y Q8_0 (8,71 GB); conversion inicial a f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py y llama-quantize, sin importance matrix) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder derivado de Qwen3-Embedding-8B, al que se le ha fusionado un adaptador LoRA entrenado por el autor. Produce embeddings de 4096 dimensiones con last-token pooling y requiere normalizacion L2 antes de comparar vectores. El contexto maximo es de 8192 tokens, que debe configurarse explicitamente en Ollama mediante `PARAMETER num_ctx 8192`, ya que de lo contrario se trunca silenciosamente a 2048 y se pierde la cola de la documentacion de herramientas largas.

El LoRA se entreno sobre 20.000 pares (la model card se interrumpe en ese punto, por lo que no se detalla la composicion completa del dataset). La receta de cuantizacion convierte a f16 y luego aplica llama-quantize sin importance matrix. Las cabezas de la version v0.1 de callbus, entrenadas sobre el modelo base, se desactivan automaticamente en estas builds porque penalizaban el rendimiento de esta version.

## Capacidades

- Generacion de embeddings de texto para similitud semantica (pipeline sentence-similarity).
- Recuperacion de herramientas MCP y OpenAPI: dada una peticion de agente, ordena las herramientas del catalogo por relevancia.
- Formato de instruccion especifico: `Instruct: Given an agent's request for a tool, retrieve the MCP tool that fulfills it.\nQuery: <request>`.
- Representacion de herramientas como JSON con los campos `server`, `name`, `description` e `inputSchema`.
- Integracion con llama.cpp y Ollama mediante la API compatible con OpenAI (`/v1`).
- Compatible con la herramienta callbus para ingesta de catalogos MCP (`callbus ingest mcp`) y servicio de recuperacion (`callbus serve`).
- Soporte de cache de embeddings en el servidor callbus (respuestas en 3-13 ms para peticiones ya vistas).

## Casos de uso

- Seleccion de herramientas en agentes MCP: el modelo indexa un catalogo de servidores MCP y, ante la peticion de un agente, devuelve las herramientas mas relevantes; con 525 herramientas el ranking alcanza un NDCG@10 de 56,22 en LiveMCPBench.
- Despliegue en portatil o estacion de trabajo sin GPU de datacenter: con la cuantizacion Q4_K_M (5 GB) funciona parcialmente en CPU sobre una RTX 3050 Ti de 4 GB, con latencias de 571-668 ms por busqueda nueva.
- Enrutamiento de function calling en produccion: integrado en pipelines de agentes para decidir que funcion invocar entre miles de candidatas, con Recall@10 de 69,88 en ToolRet (44.453 herramientas).
- Indexacion de APIs OpenAPI: el mismo formato JSON de herramienta permite construir un buscador semantico sobre especificaciones OpenAPI de una organizacion.
- Cache de recuperacion en servicios de agentes: la ingesta de un catalogo se hace una sola vez (5,4 min para 525 herramientas con Q4_K_M) y los reinicios reutilizan los vectores almacenados.
- Evaluacion offline de agentes: usar el modelo para medir si el conjunto de herramientas expuesto a un agente cubre las peticiones esperadas, comparando rankings sobre corpus propios.
- Filtrado previo en sistemas con catalogo masivo: reducir de decenas de miles de herramientas a las 10-20 mas probables antes de pasarlas a un LLM planificador, ahorrando tokens de contexto.

## Benchmarks y rendimiento

Datos de la evaluacion propia del autor (top 100 sobre el corpus completo, con instruccion y `documentation` + `instruct_query`):

LiveMCPBench (94 tareas, 525 herramientas):

| Build | NDCG@10 | Recall@5 | Recall@10 |
|---|---:|---:|---:|
| bf16, vLLM | 55,74 | 52,06 | 63,34 |
| Q4_K_M | 56,22 | 52,22 | 62,77 |
| Q8_0 | 55,41 | 52,17 | 62,80 |

MCP-Zero (2.792 peticiones, 2.792 herramientas):

| Build | NDCG@10 | top-1 | Recall@5 |
|---|---:|---:|---:|
| bf16, vLLM | 93,67 | 88,57 | 96,53 |
| Q4_K_M | 92,93 | 87,07 | 96,33 |
| Q8_0 | 93,76 | 88,72 | 96,65 |

ToolRet (7.961 peticiones, 44.453 herramientas):

| Build | NDCG@10 | cat-macro | Recall@10 | Recall@20 |
|---|---:|---:|---:|---:|
| bf16, vLLM | 58,90 | 54,36 | 69,54 | 75,25 |
| Q4_K_M | 59,51 | 54,53 | 69,88 | 75,61 |
| Q8_0 | 58,94 | 54,38 | 69,62 | 75,33 |

Segun el autor, los modelos mas pequenos de Qwen3-Embedding (0,6B y 4B) quedan 6-7 puntos por detras en LiveMCPBench y 9-11 en ToolRet.

Rendimiento medido en un portatil con RTX 3050 Ti de 4 GB y 14 GB de RAM (Ollama 0.35.1, una peticion a la vez, sin cache):

| Build | Nueva busqueda | p95 | Catalogo de 525 herramientas |
|---|---:|---:|---:|
| Q4_K_M | 571-668 ms | ~0,7 s | 5,4 min |
| Q8_0 | 780 ms | 948 ms | 8,8 min |

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere unos 5 GB de almacenamiento y puede ejecutarse parcialmente en CPU; Q8_0 requiere unos 8,7 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para Q8_0 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q4_K_M basta con 4-6 GB o incluso ejecucion mixta CPU/GPU.
- Cabe en GPU consumer: si, tanto Q4_K_M como Q8_0 en tarjetas de 8-12 GB; en 4 GB (RTX 3050 Ti) funciona con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (con `PARAMETER num_ctx 8192`), servidor callbus con API compatible OpenAI; la version bf16 se sirve con vLLM.
- Latencia y throughput: 571-668 ms por busqueda nueva con Q4_K_M y 780 ms con Q8_0 en RTX 3050 Ti; 3-13 ms para peticiones en cache; ingesta de 525 herramientas en 5,4 min (Q4_K_M) u 8,8 min (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveMCPBench NDCG@10 | ToolRet NDCG@10 | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| toolrank-emb-8b-GGUF (Q4_K_M) | 8,19B | 8192 | 56,22 | 59,51 | Apache-2.0 | GGUF |
| toolrank-emb-8b-GGUF (Q8_0) | 8,19B | 8192 | 55,41 | 58,94 | Apache-2.0 | GGUF |
| callbus-emb-8b bf16 | 8,19B | 8192 | 55,74 | 58,90 | Apache-2.0 | safetensors (vLLM) |
| Qwen3-Embedding-4B | ~4B | no disponible | 6-7 puntos por detras | 9-11 puntos por detras | Apache-2.0 | safetensors/GGUF |
| Qwen3-Embedding-0,6B | ~0,6B | no disponible | 6-7 puntos por detras | 9-11 puntos por detras | Apache-2.0 | safetensors/GGUF |

Las cifras de los modelos Qwen3-Embedding mas pequenos proceden de la afirmacion del autor en la model card; no se detallan valores absolutos.

## Limitaciones y advertencias

- La model card se interrumpe en la seccion de datos de entrenamiento ("20.000 pairs from"), por lo que no se conoce la composicion completa del dataset ni los posibles sesgos heredados.
- No se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero un ranking erroneo puede llevar al agente a invocar la herramienta equivocada.
- Q4_K_M pierde 1,5 puntos de top-1 en MCP-Zero (87,07 frente a 88,57, p < 0,0001) en peticiones cortas tipicas de agentes; para maxima fidelidad se recomienda Q8_0 si hay 9 GB disponibles.
- En Ollama es obligatorio fijar `num_ctx 8192`; con el valor por defecto (2048) se trunca la documentacion larga de herramientas sin aviso.
- Las cabezas de callbus v0.1 estan desactivadas en estas builds y no deben reutilizarse.
- Licencia Apache-2.0 permite uso comercial, pero la model card remite a la seccion "Training data" del modelo bf16 para condiciones adicionales, no incluida en la informacion disponible.
- Modelo con 266 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/yasinyaman/toolrank-emb-8b-GGUF
- Modelo base bf16: https://huggingface.co/yasinyaman/callbus-emb-8b
- Repositorio GitHub: https://github.com/yasinyaman/callbus
- Documentacion del proyecto: https://yaman.dev/callbus/
- Guia de ejecucion local: https://yaman.dev/callbus/guides/local/
- Informe de benchmarks: https://github.com/yasinyaman/callbus/blob/main/docs/reports/backlog-d1.md
