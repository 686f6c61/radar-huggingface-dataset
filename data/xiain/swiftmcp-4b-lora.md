# xiain/SwiftMCP-4B-LoRA

## Resumen

SwiftMCP-4B-LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario xiain. Su proposito es especializar un modelo pequeno (4B parametros) en el enrutamiento de herramientas y function calling dentro de arquitecturas de agentes basadas en Model Context Protocol (MCP), con enfasis en entornos locales como Dify, n8n, Ollama o llama.cpp. El modelo aborda cuatro modos de fallo tipicos de los modelos pequenos en produccion: invencion de parametros obligatorios ausentes, rechazo excesivo ante parametros opcionales, confusion entre esquemas de herramientas de servidores MCP concurrentes y bucles infinitos de reejecucion tras observaciones de herramientas.

La propuesta tecnica se apoya en una combinacion de ajuste supervisado y RPO-DPO (con rpo_alpha=0.50) sobre datos de function calling (ToolACE, APIGen, xLAM irrelevance, Glaive Function Calling v2), junto con una capa de guardrail determinista de cuatro niveles que el autor describe con latencias inferiores a 0,1 ms en p50. El modelo declara soporte bilingue ingles-chino, contexto de hasta 256K tokens (segun la model card, "sweet-spot" de trabajo) y una licencia Apache-2.0 heredada del modelo base.

Es relevante ahora porque el ecosistema MCP esta creciendo rapidamente y muchas implementaciones necesitan un enrutador de herramientas fiable que quepa en hardware modesto. SwiftMCP-4B-LoRA se posiciona como una alternativa local, sin dependencia de APIs propietarias, con metricas declaradas muy altas en tareas de ejecucion MCP y abstencion ante irrelevancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (segun model card, "sweet-spot workhorse tier") |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe repositorio hermano GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos GGUF en repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros con plantilla ChatML y sin etiquetas think (el autor indica "pure ChatML with zero think latency bloat"). El ajuste se realiza mediante PEFT y combina datos de function calling de cuatro fuentes: Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2. El autor menciona entrenamiento con RPO-DPO (rpo_alpha=0.50) y un esquema de "tripletas contrastivas de frontera" en tres vias para distinguir entre parametros obligatorios ausentes y parametros opcionales con valor por defecto.

La innovacion principal no esta en la arquitectura del transformer sino en el contrato de salida y el guardrail: el modelo emite JSON estricto con acciones tipadas (por ejemplo action="clarify", action="direct_reply") y una capa determinista de cuatro niveles filtra llamadas duplicadas (tool, canonical_args) y valida el contrato JSON. El autor declara 100% de cumplimiento de contrato JSON estricto y 0,00% de fuga de placeholders. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Function calling y tool calling con salida JSON estricta.
- Enrutamiento de herramientas MCP entre multiples servidores concurrentes (el autor cita 20-32 esquemas concurrentes).
- Desambiguacion de espacios de nombres colisionantes (por ejemplo github__ vs gitlab__ vs jira__, docker__ vs k8s__).
- Clarificacion de parametros ausentes: transita a action="clarify" y enumera missing_params en lugar de inventar valores.
- Distincion entre parametros obligatorios y opcionales para evitar rechazos innecesarios.
- Terminacion de bucles post-herramienta mediante action="direct_reply" y bloqueo determinista de llamadas duplicadas.
- Capacidad de auto-reparacion en un solo intento (1-shot self-repair) segun la model card.
- Soporte bilingue EN/ZH, incluida ejecucion MCP en chino (ZH EX 96,15%).
- Integracion declarada con Dify, n8n, Ollama y llama.cpp.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Enrutador de herramientas en agentes MCP locales: el modelo recibe el catalogo de herramientas de varios servidores MCP y decide que herramienta invocar y con que argumentos, gracias a su entrenamiento especifico en desambiguacion de espacios de nombres y a su contexto de 256K tokens para catalogos grandes.
- Automatizacion de flujos en n8n o Dify: se puede desplegar como nodo de decision para seleccionar la accion correcta entre decenas de nodos y evitar que el agente invente parametros cuando el usuario no los proporciona.
- Atencion al cliente con herramientas internas: el modelo gestiona conversaciones multi-turno y, cuando falta un dato como el identificador de pedido, solicita aclaracion en lugar de inventarlo, reduciendo errores en produccion.
- Asistente de operaciones DevOps: con espacios de nombres como docker__ y k8s__, el modelo distingue entre herramientas de contenedores y de orquestacion, adecuado para agentes que ejecutan acciones sobre infraestructura.
- Guardrail de entrada en pipelines de agentes: la capa determinista de cuatro niveles y la abstencion ante irrelevancia (87,5% en BFCL) permiten filtrar peticiones fuera de dominio antes de invocar herramientas costosas.
- Despliegue en hardware de gama media: al ser un adaptador sobre un modelo de 4B, puede ejecutarse en GPUs de consumo y en CPU mediante llama.cpp u Ollama, lo que facilita prototipos y entornos sin GPU dedicada.
- Evaluacion y monitorizacion de agentes: el contrato JSON estricto y las acciones tipadas facilitan el registro y la auditoria de decisiones del agente en produccion.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index y la model card; no estan verificados de forma independiente (verified: false).

| Benchmark | Metrica | SwiftMCP-4B (+Guardrail+1Shot) | SwiftMCP-4B (Standalone) | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|---|---|
| BFCL-600 | Overall Accuracy (System + 1-Shot Guardrail) | 79,83% | 80,67% (Standalone JSON) | No disponible |
| BFCL-600 | AST Function-Call Accuracy | 83,50% | 83,50% | No disponible |
| BFCL-600 | Irrelevance Abstention Accuracy | 87,50% | 87,50% | No disponible |
| Live-MCP-360 | Overall Accuracy | 96,94% | 96,94% | 75,28% |
| Live-MCP-360 | Execution Equivalence (EX) | 98,08% | 98,08% | 80,38% |
| Live-MCP-360 | English MCP Execution (EN EX) | 100,00% | 100,00% | 80,77% |
| Live-MCP-360 | Chinese Cross-Lingual MCP (ZH EX) | 96,15% | 96,15% | 80,00% |
| Live-MCP-360 | Same-Domain Namespace Collision Trap EX | 100,00% | 100,00% | No disponible |
| Live-MCP-360 | Missing-Parameter Clarification F1 | 86,08% | 86,08% | No disponible |
| Live-MCP-360 | Strict JSON Contract Compliance | 100,00% | 100,00% | No disponible |

El autor reporta ademas un Pareto Composite de 89,87 y una tasa de falso rechazo del 1,92% en parametros opcionales, asi como 0,00% de fuga de placeholders. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en precision completa se situa habitualmente en torno a 8-10 GB, y en cuantizacion de 4 bits puede reducirse a unos 2,5-3 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 o una A100/H100 son suficientes; tambien cabria en GPUs de consumo con al menos 6-8 GB de VRAM en cuantizacion.
- Cabe en GPU de consumo: si, segun el tamano del modelo base y la existencia de pesos GGUF en el repositorio hermano SwiftMCP-4B-GGUF.
- Opciones de despliegue: llama.cpp, Ollama, Dify, n8n y el ecosistema PEFT/Transformers; el autor cita estos entornos como objetivo.
- Latencia y throughput: no disponibles. El autor menciona latencias de guardrail inferiores a 0,1 ms en p50 y "menos de 5 ms" para el guardrail de cuatro niveles, pero no publica latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-4B-LoRA | 4B (LoRA) | 256K | Enrutamiento MCP y tool calling | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Modelo generalista con tool calling nativo | Apache-2.0 | Hugging Face |
| SwiftMCP-1.7B-LoRA / GGUF | 1,7B | No disponible | Misma familia, menor tamano | Apache-2.0 | Hugging Face |
| SwiftMCP-8B-LoRA / GGUF | 8B | No disponible | Misma familia, mayor tamano | Apache-2.0 | Hugging Face |

La comparativa directa con alternativas de otros autores (por ejemplo modelos especializados en function calling de 3-8B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false); deben tomarse con cautela.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta documentado.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen3-4B-Instruct-2507 y aplicar el adaptador; no es un modelo autonomo.
- El contexto de 256K tokens se describe como "sweet-spot" de trabajo, pero no se aportan mediciones de rendimiento en contextos muy largos.
- El guardrail determinista y las acciones tipadas (clarify, direct_reply) implican un contrato de integracion especifico; los pipelines existentes deben adaptarse a ese formato.
- Riesgo de alucinacion residual: aunque el autor reporta 0,00% de fuga de placeholders en su evaluacion, no hay verificacion externa.
- Sesgos conocidos: no documentados en la informacion disponible.
- Uso comercial permitido por la licencia Apache-2.0, sujeta a las condiciones de la licencia del modelo base.
- No se especifican limitaciones de idioma adicionales ni restricciones de despliegue en la informacion disponible.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Pesos GGUF: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Familia 1.7B GGUF: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Familia 1.7B LoRA: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Familia 8B GGUF: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Familia 8B LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset APIGen function calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xLAM irrelevance: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset Glaive Function Calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function Calling Leaderboard: https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard
