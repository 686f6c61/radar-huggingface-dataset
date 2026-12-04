# xiain/SwiftCypher-4B-GGUF

## Resumen

SwiftCypher-4B es un modelo de lenguaje especializado en la generación de consultas Cypher para bases de datos de grafos de propiedades (Neo4j, Memgraph, FalkorDB y Kùzu), desarrollado por el usuario xiain. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros, orientado a tareas de text-to-cypher y a pipelines de GraphRAG. El modelo se distribuye en formato GGUF cuantizado para su uso con Ollama y llama.cpp.

El problema que aborda es concreto: los checkpoints genéricos de text-to-cypher tienden a invertir la dirección de las relaciones (`->` frente a `<-`) y a alucinar etiquetas de nodo y propiedades inexistentes en el esquema. SwiftCypher-4B combina una receta de entrenamiento multitarea (70% generación bilingüe, 20% autorreparación guiada por errores con 1-shot y 10% rechazo ante esquema ausente) con un verificador determinista de AST openCypher y lista blanca direccional que, según el autor, opera en menos de 2 ms.

El modelo es relevante para equipos que construyen asistentes de consulta sobre grafos de conocimiento y necesitan una opción ligera, bilingüe (inglés y chino) y desplegable en hardware modesto. No emplea modo de razonamiento extendido (es un modelo no-think) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (3,99 GB), Q4_K_M (2,33 GB) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (existe tambien un adaptador LoRA en repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros, y se ajusta mediante LoRA para la tarea de generacion de Cypher. La receta de entrenamiento declarada por el autor es multitarea con tres componentes: un 70% de generacion bilingue (ingles y chino), un 20% de autorreparacion guiada por errores en modo 1-shot y un 10% de rechazo cuando falta el esquema. El dataset de referencia citado es `neo4j/text2cypher-2025v1`.

La innovacion tecnica destacable no reside solo en el ajuste fino, sino en el sistema que lo acompaña: un verificador determinista que parsea el AST de openCypher y valida la direccionalidad de las relaciones contra una lista blanca de pares `(StartLabel)-[:REL]->(EndLabel)`. Este guardrail, segun el autor, se ejecuta en menos de 2 ms y no requiere LLM. El modelo no emplea etiquetas think (es un checkpoint no-think), lo que reduce la latencia frente a alternativas con razonamiento extendido. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas Cypher a partir de lenguaje natural para Neo4j, Memgraph, FalkorDB y Kùzu.
- Generacion bilingue en ingles y chino.
- Autorreparacion de consultas erroneas en modo 1-shot guiado por el error devuelto por el motor de grafos.
- Rechazo controlado ante esquemas ausentes o incompletos (anti-alucinacion), con un F1 declarado de 89,26 en la prueba de rechazo.
- Cumplimiento estricto de salida JSON (99,33% declarado).
- Integracion en pipelines de GraphRAG y asistentes sobre grafos de conocimiento.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de consulta sobre Neo4j: el modelo traduce preguntas en lenguaje natural a Cypher y el guardrail direccional corrige inversiones de relacion antes de ejecutar, lo que reduce errores silenciosos en produccion.
- Pipeline de GraphRAG: se usa como generador de consultas sobre un grafo de conocimiento para recuperar contexto estructurado que luego alimenta a un LLM mayor, aprovechando su bajo coste de inferencia.
- Autorreparacion en produccion: ante un error de sintaxis o de esquema devuelto por el motor, el modo 1-shot reintenta la consulta corrigiendo el fallo, lo que mejora la tasa de exito sin intervencion humana.
- Despliegue en edge o CPU: con la cuantizacion Q4_K_M (2,33 GB) cabe en portatiles de 8 GB de RAM y en servidores de CPU con alta concurrencia, adecuado para entornos sin GPU.
- Migracion entre motores de grafos: al cubrir Neo4j, Memgraph, FalkorDB y Kùzu, sirve para generar consultas portables o adaptar consultas entre dialectos compatibles con openCypher.
- Atencion a usuarios bilingues: el soporte de ingles y chino permite atender a usuarios de ambas lenguas en una misma aplicacion de consulta sobre grafos.
- Validacion previa en CI/CD: el CLI `--check` con verificacion de AST permite validar consultas generadas en pipelines de integracion antes de desplegarlas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | SwiftCypher-4B | Neo4j-Gemma-3-4B-2025.04 | Qwen2.5-Coder-3B-Instruct | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|---|---|
| Kuzu Live EX (EN+ZH) | 72,08% | 70,42% | 51,67% | 51,67% |
| Direction-Trap EX | 61,67% | 50,00% | 41,67% | 38,33% |
| Missing-Schema Refusal F1 | 89,26% | 0,00% | 78,79% | 88,89% |
| Neo4j 2025v1 Schema+Dir Valid | 95,60% | 94,80% | 55,60% | 65,40% |
| Neo4j 2025v1 Structural F1 | 91,86% | 92,55% | 79,60% | 81,14% |
| Strict JSON % | 99,33% | 0,00% | 100,00% | 100,00% |
| p50 Latency (bs=1) | 813 ms | 2249 ms | 913 ms | 1695 ms |

Nota: la comparativa mezcla dos pistas de evaluacion (Track 1 NativeRaw y Track 2 con guardrail y 1-shot), segun la propia model card. El autor declara que SwiftCypher-4B obtiene los mismos resultados en modo standalone y con guardrail.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB para Q8_0 (3,99 GB de pesos) y alrededor de 2,5-3 GB para Q4_K_M (2,33 GB de pesos), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q8_0; 4 GB o mas para Q4_K_M. Cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Consumer GPU: si, el modelo cabe holgadamente en GPUs de consumo. La model card recomienda 8 GB de RAM para Q4_K_M en portatiles y 16 GB o mas para Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SwiftCypher-4B-GGUF:Q8_0` o `:Q4_K_M`), llama.cpp y, por extension del formato GGUF, servidores compatibles con GGUF. La model card menciona un gateway FastAPI en el repositorio de GitHub.
- Latencia: p50 de 813 ms con batch size 1 segun el autor. No se declara throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Kuzu Live EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCypher-4B | 4,02 B | no disponible | 72,08% | Apache 2.0 | GGUF + LoRA en HF |
| Neo4j-Gemma-3-4B-2025.04 | ~4 B | no disponible | 70,42% | no disponible | oficial Neo4j |
| Qwen2.5-Coder-3B-Instruct | 3 B | no disponible | 51,67% | no disponible | HF |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 51,67% | Apache 2.0 | HF |

SwiftCypher-4B mejora a su modelo base en todas las metricas declaradas y supera ligeramente a Neo4j-Gemma-3-4B en ejecucion Kuzu Live y en direccionalidad, aunque queda por detras en F1 estructural sobre Neo4j 2025v1 (91,86 frente a 92,55). La ventaja principal frente a alternativas es el guardrail determinista y el rechazo anti-alucinacion, que Neo4j-Gemma no ofrece (0% en refusal F1).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El modelo solo soporta ingles y chino; no se declara soporte de castellano ni de otras lenguas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar su uso con esquemas de grafo muy extensos.
- El rendimiento en Direction-Trap EX es del 61,67%, lo que implica que casi un 40% de los casos con direccionalidad ambigua pueden fallar sin el guardrail; el sistema depende de ese verificador externo para alcanzar las cifras declaradas.
- Riesgo de alucinacion de etiquetas y propiedades cuando el esquema no se proporciona completo; el modelo esta entrenado para rechazar, pero el F1 de rechazo es del 89,26%, no del 100%.
- No se declara soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos agenticos complejos.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen3-4B-Instruct-2507 para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SwiftCypher-4B-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SwiftCypher-4B-LoRA
- Repositorio GitHub: https://github.com/2422725977/swift-cypher
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de referencia: neo4j/text2cypher-2025v1 (en Hugging Face Datasets)
