# nolanvo5894/sparkie-1

## Resumen

Sparkie-1 es un adaptador LoRA de tipo GGUF F16 de 133 MB entrenado sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario nolanvo5894. Su proposito es especializar un modelo pequeno (4B) en la generacion de llamadas de herramienta MCP (Model Context Protocol) para RelateDB, una base de datos de grafos con capacidades de busqueda vectorial y full-text. El adaptador se distribuye como un fichero GGUF que se carga junto al modelo base cuantizado Q4_K_M (5,34 GB) mediante llama.cpp.

El modelo resuelve un problema concreto: que un LLM local de gama baja pueda emitir consultas Cypher correctas y seguras contra esquemas de base de datos que no ha visto durante el entrenamiento. Segun la model card, supera a modelos de 120B en tareas MCP de RelateDB sobre esquemas no vistos, lo que lo posiciona como motor local para aplicaciones agenticas de graph-RAG. El entrenamiento combina SFT, GRPO con recompensa basada en ejecucion real y un pulido DPO orientado a idioms especificos de Cypher.

La relevancia actual radica en su enfoque de ejecucion 100% local en portatiles de consumo e incluso telefonos, con una licencia MIT para los pesos del adaptador. Es un ejemplo de especializacion estrecha: no pretende ser un modelo generalista, sino un componente de tool-calling para un ecosistema concreto (RelateDB + MCP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B) con adaptador LoRA; el adaptador es un fichero GGUF F16 |
| Parametros totales | 69.763.072 (adaptador, segun safetensors); modelo base ~4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Adaptador en F16 GGUF; modelo base en Q4_K_M (5,34 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para el adaptador; pesos base bajo licencia Gemma de Google |
| Formato de pesos | GGUF (adaptador LoRA); modelo base GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un transformer de aproximadamente 4B parametros. El LoRA se entrena con `finetune_vision_layers=False` y `finetune_audio_layers=False`, es decir, solo sobre capas de texto, lo que lo convierte en un adaptador estrictamente textual. El fichero resultante es un GGUF F16 de 133 MB que se carga dinamicamente en llama.cpp o node-llama-cpp junto al modelo base cuantizado.

El proceso de entrenamiento tiene cuatro fases: primero se construyen entornos sinteticos multi-esquema de RelateDB (grafos, vectores y full-text) con un oraculo de recompensa basado en ejecucion real que soporta consultas de solo lectura y verificacion transaccional con rollback; despues se aplica SFT de arranque en frio sobre trayectorias MCP multi-turno verificadas; a continuacion se realiza GRPO multi-turno con filtrado de dificultad offline (Goldilocks); y finalmente un pulido DPO-Positivo con pares de preferencia contrastivos orientados a idioms de Cypher especificos de RelateDB (sintaxis de parentesis WRRF, patrones de aristas no dirigidas, matching case-insensitive, `WITH` antes de `WHERE`). Los scripts y el harness de evaluacion son de codigo abierto.

## Capacidades

- Generacion de llamadas de herramienta MCP para RelateDB: `get_schema`, `read_cypher` y `write_cypher`.
- Generacion de consultas Cypher correctas sobre esquemas no vistos (schema-agnostic).
- Busqueda hibrida WRRF combinando indices vectoriales y full-text (`COMBINE (VECTOR INDEX ..., FULLTEXT INDEX ...) USING WRRF`).
- Escrituras seguras con verificacion transaccional y rollback, con guardrails de solo lectura.
- Consultas de rutas en grafo: `shortestPath`, `allShortestPaths` y filtrado temporal.
- Razonamiento multi-paso y agentico dentro de flujos MCP.
- Capacidades de Graph RAG y respuestas con citas (sin regresion catastrofica segun la model card).
- Soporte de tool calling via plantilla Jinja en llama-server (`--jinja`).
- Modelo exclusivamente textual: no conserva vision ni audio del base.

## Casos de uso

- Asistente de segundo cerebro local: la aplicacion Sparkie integra el adaptador con un workspace RelateDB embebido para consultar y escribir en un grafo de conocimiento personal desde el portatil, sin enviar datos a la nube.
- Graph RAG sobre documentacion corporativa: el modelo traduce preguntas en lenguaje natural a Cypher sobre un esquema desconocido, permitiendo desplegar un motor de recuperacion aumentada sobre grafos empresariales de cientos de miles de nodos.
- Agente de escritura segura en bases de datos: gracias a las escrituras transaccionales verificadas con rollback, puede usarse en pipelines que insertan o actualizan nodos y relaciones con garantias de reversibilidad.
- Integracion en aplicaciones Node.js: mediante node-llama-cpp y `@relate/relate`, se embebe en herramientas de escritorio o servidores ligeros para ofrecer tool calling local sin dependencia de APIs externas.
- Busqueda hibrida en corpus mixtos: combinando indices vectoriales y full-text con WRRF, es adecuado para sistemas de busqueda sobre papers o codigo donde se necesita recuperacion semantica y lexica simultanea.
- Cliente MCP contra `relate serve --mcp stdio`: sirve como motor de razonamiento en cualquier aplicacion agentica que hable MCP con RelateDB, sustituyendo a modelos mucho mayores en coste y latencia.
- Extension de navegador y captura de conocimiento: la app Sparkie incluye un clipper de Chrome que envia contenido al grafo, con el modelo generando las consultas de insercion y recuperacion.

## Benchmarks y rendimiento

Evaluacion sobre 99 tareas MCP de RelateDB en dos esquemas 100% no vistos (un grafo personal de 2.933 entidades y un grafo empresarial de 261.000 nodos), con el mismo prompt y oraculo de ejecucion en vivo:

| Modelo | Tamano | Puntuacion | Precision |
|---|---|---|---|
| Sparkie-1 (Gemma 4 E4B + LoRA 133 MB) | 4B (Q4 local) | 86 / 99 | 86,9% |
| Nemotron-3-Super | 120B | 82 / 99 | 82,8% |
| Gemma 4 12B | 12B | 78 / 99 | 78,8% |
| GPT-OSS 120B | 120B | 72 / 99 | 72,7% |
| Inkling 2 Mini | Open | 62 / 99 | 62,6% |

Desglose por categoria en esquemas no vistos: 5/5 en busqueda hibrida WRRF (frente a 2/5 en el modelo de 120B), 9/9 en escrituras seguras verificadas con rollback, 6/6 en rutas de grafo (`shortestPath`, `allShortestPaths`, filtrado temporal) y 6/6 en no regresion general de la aplicacion (Graph RAG y respuestas con citas). No se han publicado resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Q4_K_M ocupa 5,34 GB; con contexto de 12.288 tokens y el adaptador de 133 MB, se estiman entre 6 y 8 GB de memoria total.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). La model card afirma que cabe incluso en telefonos.
- GPU recomendadas: RTX 4090 o A100/H100 para mayor throughput; RTX 3060/4060 para uso local.
- Despliegue: llama.cpp (`llama-server` con `--lora`, `-c 12288`, `--jinja`, `--repeat-penalty 1.0`), node-llama-cpp con `lora.adapters`, y la aplicacion Sparkie (macOS Apple Silicon, Linux, Windows).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica de configuracion: mantener `--repeat-penalty 1.0` (desactivado) para no penalizar JSON estructurado ni identificadores Cypher.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (99 tareas RelateDB MCP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparkie-1 | ~4B + LoRA 133 MB | 12.288 | 86,9% | MIT (adaptador) | GGUF en HF |
| Nemotron-3-Super | 120B | no disponible | 82,8% | no disponible | no disponible |
| Gemma 4 12B | 12B | no disponible | 78,8% | Gemma | no disponible |
| GPT-OSS 120B | 120B | no disponible | 72,7% | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente textual: no hereda las capacidades de vision ni audio del base Gemma 4 E4B.
- Solo soporta ingles; no se ha validado su comportamiento en castellano u otros idiomas.
- Especializado en RelateDB y Cypher: su rendimiento fuera de ese dominio (generacion general, codigo, matematicas) no esta documentado y probablemente sea inferior al del base.
- Los benchmarks son autoinformados por el autor sobre 99 tareas y dos esquemas; no hay evaluacion independiente.
- Riesgo de alucinacion en identificadores de esquema o sintaxis Cypher no cubiertos por el entrenamiento; el uso de escrituras requiere guardrails y verificacion transaccional.
- La licencia MIT cubre solo el adaptador; los pesos base retienen la licencia Gemma de Google, con sus restricciones de uso comercial.
- Requiere cargar el modelo base Q4_K_M (5,34 GB) ademas del adaptador; no es un modelo autonomo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.
- La configuracion de decodificacion es sensible: penalizaciones de repeticion distintas de 1.0 pueden romper el JSON de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/nolanvo5894/sparkie-1
- Repositorio GitHub (codigo de entrenamiento y app): https://github.com/nolanvo5894/sparkie
- Scripts de entrenamiento: https://github.com/nolanvo5894/sparkie/tree/main/train
- Cliente de prueba MCP: https://github.com/nolanvo5894/sparkie/blob/main/train/test_live_relate_mcp.py
- Releases de Sparkie (v0.2.0): https://github.com/nolanvo5894/sparkie/releases/tag/v0.2.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF del modelo base: https://huggingface.co/ggml-org/gemma-4-E4B-it-GGUF
