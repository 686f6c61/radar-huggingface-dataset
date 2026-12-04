# xiain/SwiftCypher-4B-LoRA

## Resumen

SwiftCypher-4B es un ajuste fino mediante LoRA sobre Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario xiain, especializado en la traducción de lenguaje natural a Cypher (text-to-cypher) para bases de datos de grafos de propiedades como Neo4j, Memgraph, FalkorDB y Kuzu. El modelo aborda un problema concreto en los pipelines de GraphRAG: los checkpoints genéricos de text-to-cypher tienden a invertir la dirección de las relaciones (`->` frente a `<-`) e inventar etiquetas de nodo o propiedades inexistentes en el esquema.

La propuesta combina una receta de entrenamiento multitarea (70% generación bilingüe, 20% autorreparación guiada por error a un tiro y 10% rechazo ante esquema ausente) con un verificador determinista de AST de openCypher y lista blanca direccional que opera en menos de 2 ms. Con 4B parámetros y licencia Apache 2.0, está pensado para despliegues ligeros en entornos de producción con requisitos de latencia ajustados.

Es relevante ahora porque los ecosistemas de bases de datos de grafos están adoptando GraphRAG de forma masiva y necesitan modelos pequeños, desplegables en local, que no alucinen esquemas y que devuelvan JSON estricto para integrarse en agentes y APIs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (modelo base); el adaptador LoRA se distribuye por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (3,99 GB) y Q4_K_M (2,33 GB) en los artefactos GGUF publicados |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros en su variante no-thinking (sin etiquetas think). Sobre esa base se entrena un adaptador LoRA con una receta multitarea 3-en-1: un 70% de generación bilingüe de Cypher a partir de lenguaje natural, un 20% de autorreparación guiada por error a un tiro (el modelo recibe el error de ejecución y corrige la consulta) y un 10% de rechazo ante esquemas ausentes, diseñado para evitar la invención de etiquetas y propiedades.

El dataset declarado es neo4j/text2cypher-2025v1, complementado con un conjunto propio denominado SwiftCypher-Kuzu-Live-300 para la evaluación en ejecución real. La innovación técnica destacable no reside solo en el ajuste, sino en el verificador determinista que acompaña al modelo: un validador de AST de openCypher con lista blanca direccional `(StartLabel)-[:REL]->(EndLabel)` que resuelve en menos de 2 ms y que se aplica como guardarraíl sobre la salida del LLM, sin coste adicional de inferencia.

## Capacidades

- Generación de consultas Cypher a partir de lenguaje natural para Neo4j, Memgraph, FalkorDB y Kuzu.
- Autorreparación a un tiro: corrige consultas fallidas usando el mensaje de error de ejecución.
- Rechazo ante esquema ausente o insuficiente (anti-alucinación), en lugar de inventar etiquetas o propiedades.
- Cumplimiento estricto de JSON en la salida (99,33% declarado), apto para integración en APIs y agentes.
- Soporte bilingüe inglés-chino.
- Capacidad de razonamiento multi-paso orientada a pipelines GraphRAG.
- No se declara soporte explícito de tool calling ni de visión en la información disponible.
- Modo no-thinking: no emplea etiquetas think, lo que reduce latencia frente a variantes razonadoras.

## Casos de uso

- GraphRAG en producción: el modelo traduce preguntas de usuario a Cypher sobre un esquema conocido y el verificador de AST filtra direcciones y etiquetas antes de ejecutar, reduciendo consultas fallidas en pipelines de recuperación aumentada.
- Asistentes de consulta para bases de datos de grafos: se integra en interfaces conversacionales donde el usuario pregunta en lenguaje natural y el modelo devuelve Cypher válido con JSON estricto para la capa de presentación.
- Autorreparación en agentes: cuando una consulta falla en ejecución, el modelo recibe el error y genera una corrección en un solo tiro, lo que encaja en bucles de agente con reintentos acotados.
- Despliegue en el borde o en local: con la cuantización Q4_K_M (2,33 GB) cabe en portátiles de 8 GB de RAM y en GPUs de consumo, lo que permite ejecutar text-to-cypher sin depender de la nube.
- Generación de consultas en CI/CD y herramientas de desarrollo: el CLI `--check` del repositorio permite validar Cypher generado en pipelines sin invocar al LLM, útil para pruebas de regresión de esquemas.
- Enriquecimiento de conocimiento con Kuzu o FalkorDB: el modelo está entrenado y evaluado contra Kuzu Live, lo que lo hace adecuado para prototipos de grafos embebidos y análisis de datos locales.
- Filtrado anti-alucinación en APIs públicas: la capacidad de rechazo ante esquema ausente evita que el modelo devuelva consultas con etiquetas inventadas cuando el esquema no está en el contexto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Sistema / Modelo | Track | Kuzu Live EX (EN+ZH) | Direction-Trap EX | Missing-Schema Refusal F1 | Neo4j 2025v1 Schema+Dir Valid | Neo4j 2025v1 Structural F1 | Strict JSON % | p50 Latency (bs=1) |
|---|---|---|---|---|---|---|---|---|
| SwiftCypher-4B (+Guardrail+1Shot) | Track 2 | 72,08% | 61,67% | 89,26% | 95,60% | 91,86% | 99,33% | 813 ms |
| SwiftCypher-4B (Standalone) | Track 2 | 72,08% | 61,67% | 89,26% | 95,60% | 91,86% | 99,33% | 813 ms |
| Neo4j-Gemma-3-4B-2025.04 (Official) | Track 1 (NativeRaw) | 70,42% | 50,00% | 0,00% | 94,80% | 92,55% | 0,00% (Track 2) | 2249 ms |
| Qwen2.5-Coder-3B-Instruct | Track 1 (NativeRaw) | 51,67% | 41,67% | 78,79% | 55,60% | 79,60% | 100,00% (Track 2) | 913 ms |
| Qwen3-4B-Instruct-2507 (Base) | Track 1 (NativeRaw) | 51,67% | 38,33% | 88,89% | 65,40% | 81,14% | 100,00% (Track 2) | 1695 ms |

Nota: los resultados de la model card están declarados por el autor y no cuentan con verificación independiente. Las cifras de latencia corresponden a p50 con batch size 1.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4-5 GB en Q8_0 (pesos de 3,99 GB más overhead) y unos 3 GB en Q4_K_M (pesos de 2,33 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de alta concurrencia; el modelo es lo bastante pequeño para GPUs de gama media.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 6 GB o más y con Q8_0 en GPUs de 8 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SwiftCypher-4B-GGUF:Q8_0`), llama.cpp con los GGUF publicados, vLLM o TGI cargando el adaptador LoRA sobre el modelo base, y FastAPI mediante la puerta de producción del repositorio.
- Latencia y throughput: p50 de 813 ms con batch size 1 según el autor; el verificador de AST añade menos de 2 ms. No se publican cifras de throughput con mayor concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Kuzu Live EX | Direction-Trap EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SwiftCypher-4B | 4B (LoRA) | no disponible | 72,08% | 61,67% | Apache 2.0 | HF (LoRA + GGUF) |
| Neo4j-Gemma-3-4B-2025.04 | 4B | no disponible | 70,42% | 50,00% | no disponible | Oficial Neo4j |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | 51,67% | 41,67% | Apache 2.0 | HF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 51,67% | 38,33% | Apache 2.0 | HF |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; conviene reproducirlos antes de adoptar el modelo en producción.
- El modelo solo cubre inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- La longitud de contexto no se especifica en la información disponible, lo que impide evaluar su comportamiento con esquemas de grafo extensos.
- Aunque la receta incluye rechazo ante esquema ausente, persiste el riesgo de alucinación en esquemas ambiguos o incompletos; el guardarraíl de AST mitiga pero no elimina el problema.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador se distribuye por separado del modelo base: es necesario cumplir también la licencia de Qwen3-4B-Instruct-2507.
- El modelo está orientado exclusivamente a Cypher y bases de datos de grafos; no es un modelo generalista y su rendimiento en otras tareas no está evaluado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SwiftCypher-4B-LoRA
- Pesos GGUF: https://huggingface.co/xiain/SwiftCypher-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub: https://github.com/2422725977/swift-cypher
- Dataset de entrenamiento: https://huggingface.co/datasets/neo4j/text2cypher-2025v1
