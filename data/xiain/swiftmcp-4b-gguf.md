# xiain/SwiftMCP-4B-GGUF

## Resumen

SwiftMCP-4B-GGUF es un modelo de enrutamiento de herramientas y function calling, publicado por el usuario xiain, derivado mediante ajuste fino supervisado y preferencias (RPO-DPO) del modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es actuar como router local de herramientas dentro de agentes basados en Model Context Protocol (MCP), resolviendo los fallos tipicos de los modelos pequenos en produccion: invencion de parametros obligatorios, rechazo excesivo ante parametros opcionales, colisiones de espacio de nombres entre servidores MCP concurrentes y bucles infinitos de reejecucion tras observar resultados de herramientas.

El modelo tiene 4.022.468.096 parametros en formato denso (no es MoE), se distribuye en cuantizaciones GGUF para llama.cpp y Ollama, y esta pensado para despliegue en local junto a frameworks de automatizacion como Dify o n8n. La model card declara una ventana de contexto de 256K tokens ("sweet-spot workhorse tier"), heredada del modelo base Qwen3, e incluye una capa de guardrail determinista de cuatro niveles con latencia declarada inferior a 5 ms y p50 inferior a 0,1 ms.

Su relevancia actual reside en que cubre una necesidad concreta del ecosistema de agentes: un enrutador bilingue ingles/chino, con licencia Apache-2.0, que no requiere GPU de datacenter y que produce contratos JSON estrictos. La model card reporta un 100% de cumplimiento de contrato JSON y un 100% de precision en trampas de colision de espacios de nombres en su benchmark propio Live-MCP-360.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), ajuste fino con RPO-DPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF (el repositorio ocupa 6,8 GB; la model card no detalla los niveles exactos de cuantizacion incluidos) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio hermano en PEFT LoRA: SwiftMCP-4B-LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se ajusta mediante una combinacion de RPO-DPO (con rpo_alpha=0.50) sobre datos de function calling y enrutamiento de herramientas. La model card cita como datasets de entrenamiento Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2. El entrenamiento emplea plantilla ChatML pura, sin etiquetas think, lo que segun el autor elimina la latencia asociada al modo de razonamiento de Qwen3.

La innovacion principal no esta en la arquitectura del transformer sino en el diseno del comportamiento: el modelo aprende a transitar a `action="clarify"` cuando falta un parametro obligatorio, enumerando los parametros ausentes en lugar de inventarlos; se entrena con tripletas contrastivas de frontera para evitar rechazos ante parametros opcionales; y gestiona espacios de nombres de hasta 20-32 esquemas MCP concurrentes. Ademas, la model card describe un guardrail determinista de cuatro niveles (con bloqueo de llamadas duplicadas `(tool, canonical_args)`) que complementa al modelo en el pipeline de ejecucion.

## Capacidades

- Enrutamiento de herramientas y function calling con salida JSON estricta (100% de cumplimiento de contrato declarado).
- Clarificacion de parametros ausentes: enumera `missing_params` y formula una pregunta de seguimiento en el idioma del usuario.
- Abstención ante peticiones irrelevantes (87,5% de precision declarada en BFCL Irrelevance).
- Desambiguacion de herramientas entre servidores MCP concurrentes con espacios de nombres solapados (github, gitlab, jira, docker, k8s).
- Terminacion de turnos de observacion de herramientas mediante `action="direct_reply"`, evitando bucles de reejecucion.
- Capacidades multilingues en ingles y chino, con ejecucion MCP cruzada declarada del 96,15% en chino.
- Integracion declarada con Dify, n8n, Ollama y llama.cpp.
- Generacion de texto conversacional (pipeline text-generation).

## Casos de uso

- Router de herramientas en agentes MCP locales: el modelo recibe el catalogo de herramientas de varios servidores MCP y decide que herramienta invocar con que argumentos, usando la desambiguacion por espacio de nombres para evitar colisiones entre servidores del mismo dominio.
- Automatizacion de flujos en n8n y Dify: se integra como nodo de decision que transforma lenguaje natural en llamadas a herramientas concretas, manteniendo contratos JSON estrictos que los nodos posteriores pueden consumir sin validacion adicional.
- Agentes de atencion al cliente con herramientas: ante una peticion incompleta, el modelo no inventa identificadores de pedido ni correos, sino que solicita los parametros que faltan, reduciendo errores operativos en sistemas de ticketing.
- Orquestacion de operaciones de infraestructura: con espacios de nombres como docker y k8s, el modelo distingue herramientas homonimas de distintos servidores, adecuado para asistentes de operaciones que deben elegir el backend correcto.
- Asistentes bilingues ingles/chino en local: para equipos con usuarios en ambos idiomas, el modelo responde y clarifica en el idioma del usuario sin depender de servicios en la nube.
- Guardrail de entrada en pipelines de agentes: la capa determinista de cuatro niveles y la capacidad de abstenerse permiten filtrar peticiones irrelevantes o mal formadas antes de ejecutar herramientas con efectos secundarios.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser un modelo de 4B en GGUF, puede ejecutarse en portatiles y equipos de sobremesa con llama.cpp u Ollama para prototipado de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Evaluacion sobre 960 casos held-out: 600 prompts estratificados de BFCL v3 y 360 casos bilingues de SwiftMCP-Live-MCP-360 sobre 10 servidores MCP simulados con estado.

| Metrica | SwiftMCP-4B (+Guardrail+1Shot) | SwiftMCP-4B (Standalone) | Qwen3-4B-Instruct-2507 (Track 1 Native) | Delta vs. base |
|---|---|---|---|---|
| Live-MCP-360 Overall Accuracy | 96,94% | 96,94% | 75,28% | +21,66% |
| Live-MCP Execution Equivalence (EX) | 98,08% | 98,08% | 80,38% | +17,70% |
| English MCP Execution (EN EX) | 100,00% | 100,00% | 80,77% | +19,23% |
| Chinese Cross-Lingual MCP (ZH EX) | 96,15% | 96,15% | 80,00% | +16,15% |
| Same-Domain Namespace Collision Trap EX | 100,00% | 100,00% | no disponible | no disponible |
| Missing-Parameter Clarification F1 | 86,08% | 86,08% | no disponible | no disponible |
| Strict JSON Contract Compliance | 100,00% | 100,00% | no disponible | no disponible |
| BFCL-600 Overall Accuracy (System + 1-Shot Guardrail) | 79,83% | 80,67% | no disponible | no disponible |
| BFCL AST Function-Call Accuracy | 83,50% | 83,50% | no disponible | no disponible |
| BFCL Irrelevance Abstention Accuracy | 87,50% | 87,50% | no disponible | no disponible |

La model card menciona ademas un Pareto Composite de 89,87 y una tasa de falso rechazo del 1,92% ante parametros opcionales, sin detallar el metodo de calculo.

## Requisitos de hardware

- VRAM estimada: para un modelo denso de 4B en GGUF, las cuantizaciones de 4 bits requieren aproximadamente 2,5-3 GB de VRAM o memoria unificada; las de 8 bits, alrededor de 4,5-5 GB. El repositorio completo ocupa 6,8 GB, lo que sugiere la presencia de varias cuantizaciones.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para las cuantizaciones de 4 bits; en entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque permitirian mayor paralelismo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas. Tambien puede ejecutarse en CPU mediante llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (la model card etiqueta el modelo como `endpoints_compatible`). No se menciona soporte explicito de vLLM o TGI para el formato GGUF.
- Latencia y throughput: no se publican cifras de throughput. La model card declara una latencia del guardrail de cuatro niveles inferior a 5 ms y p50 inferior a 0,1 ms, pero no la latencia de generacion del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-4B-GGUF | 4,02B | 256K (declarado) | Router MCP y function calling bilingue EN/ZH | Apache-2.0 | Hugging Face (GGUF y LoRA) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | Modelo generalista de instrucciones | Apache-2.0 | Hugging Face |
| SwiftMCP-1.7B-GGUF | 1,7B (aproximado) | no disponible | Misma familia, menor tamano | Apache-2.0 | Hugging Face |
| SwiftMCP-8B-GGUF | 8B (aproximado) | no disponible | Misma familia, mayor tamano | Apache-2.0 | Hugging Face |

La comparativa con modelos de otras familias orientados a function calling no esta disponible en la informacion proporcionada. Los datos del modelo base Qwen3-4B-Instruct-2507 recogidos en la tabla de benchmarks proceden de la evaluacion del propio autor.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tratarse como indicativos.
- El soporte de idiomas se limita a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- El modelo esta especializado en enrutamiento de herramientas; su calidad como modelo conversacional generalista no esta evaluada y puede ser inferior a la del base.
- Los resultados de BFCL-600 (79,83%-80,67%) indican que aun comete errores en function calling general, aunque sean menores que en modelos base comparables.
- La ventana de 256K tokens esta declarada en la model card, pero no se documenta el rendimiento real a contextos muy largos ni el coste de memoria asociado.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de los datasets de entrenamiento citados (ToolACE, APIGen, xLAM, Glaive) antes de un uso comercial a gran escala.
- El guardrail determinista de cuatro niveles se describe como parte del pipeline del autor; su disponibilidad y comportamiento fuera de ese pipeline no estan detallados.
- Riesgo de alucinacion en parametros: el modelo esta entrenado para evitarlo, pero la model card no reporta una tasa de fuga de marcadores de posicion distinta de 0,00% en su propio benchmark; no hay validacion externa.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del repositorio, con cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio LoRA hermano: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Familia 1.7B GGUF: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Familia 1.7B LoRA: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Familia 8B GGUF: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Familia 8B LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset APIGen function calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xLAM irrelevance: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset Glaive function calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
