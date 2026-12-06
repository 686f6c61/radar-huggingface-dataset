# xiain/SwiftMCP-1.7B-LoRA

## Resumen

SwiftMCP-1.7B-LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario xiain, especializado en enrutamiento de herramientas y function calling para agentes locales basados en Model Context Protocol (MCP). El modelo no pretende ser un asistente generalista, sino un componente especializado ("sidecar") que decide qué herramienta invocar, con qué argumentos y cuándo debe abstenerse o pedir aclaración al usuario. Está pensado para integrarse en orquestadores como Dify, n8n, Ollama o llama.cpp.

La propuesta de valor se centra en eliminar cuatro modos de fallo típicos de los modelos pequeños en producción: la invención de parámetros obligatorios ausentes, el rechazo excesivo ante parámetros opcionales, la colisión de espacios de nombres entre servidores MCP concurrentes y los bucles infinitos de reejecución tras una observación de herramienta. Para ello combina un ajuste supervisado (SFT) con una fase de preferencias (RPO-DPO) en una proporción 0,80/0,20, y se apoya en una capa de guardrail determinista de cuatro niveles.

El modelo se distribuye con licencia Apache-2.0, soporta inglés y chino, y mantiene el formato ChatML puro de Qwen3 sin etiquetas think, lo que reduce la latencia. Existe una familia completa (1.7B, 4B y 8B) con variantes LoRA y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B; el adaptador LoRA es un subconjunto adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible para este repositorio LoRA; existe una variante GGUF hermana (SwiftMCP-1.7B-GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); variante GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El entrenamiento combina una fase de ajuste supervisado (SFT) con una fase de optimizacion de preferencias denominada RPO-DPO, en una proporcion declarada de 0,80 SFT y 0,20 RPO-DPO (configuracion "WARP80"). Los datasets citados en la model card son Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2, orientados a function calling, deteccion de irrelevancia y abstencion.

La innovacion principal no reside solo en el ajuste, sino en el diseno del contrato de salida. El modelo emite acciones estructuradas (por ejemplo, invocar herramienta, pedir aclaracion o responder directamente) y se apoya en una capa de guardrail determinista de cuatro niveles que, segun el autor, opera con latencia inferior a 0,1 ms en p50 y bloquea llamadas duplicadas con los mismos argumentos canonicos. El entrenamiento incluye tripletes contrastivos de frontera para distinguir entre parametros obligatorios ausentes y parametros opcionales con valor por defecto, reduciendo el rechazo innecesario. El formato es ChatML puro, sin etiquetas think, para evitar sobrecoste de latencia.

## Capacidades

- Enrutamiento de herramientas y function calling con salida JSON estricta y contrato de cumplimiento declarado del 99,72 %.
- Seleccion entre multiples servidores MCP concurrentes (20-32 esquemas) con desambiguacion de espacios de nombres solapados (github, gitlab, jira, docker, k8s, etc.).
- Transicion a modo de aclaracion cuando faltan parametros obligatorios, enumerando los campos ausentes y formulando una pregunta en el idioma del usuario.
- Deteccion de irrelevancia y abstencion controlada cuando la peticion no requiere herramienta.
- Terminacion de turnos de observacion de herramienta mediante respuesta directa, evitando bucles de reejecucion.
- Capacidades multilingues limitadas a ingles y chino, con ejecucion MCP cruzada en chino declarada en el 99,23 %.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Orquestacion de agentes locales sobre MCP: el modelo actua como enrutador que recibe el catalogo de herramientas de varios servidores y decide cual invocar, con que argumentos y en que orden, lo que encaja en despliegues de escritorio con Ollama o llama.cpp.
- Integracion en Dify y n8n: se puede usar como nodo de decision previo a la ejecucion de acciones, validando el contrato JSON antes de disparar flujos de automatizacion y pidiendo aclaracion cuando faltan datos.
- Asistentes de atencion al cliente con acciones: ante una peticion como "cancela mi pedido", el modelo detecta la ausencia del identificador de pedido y solicita aclaracion en lugar de inventar un valor, lo que evita acciones destructivas.
- Automatizacion de operaciones DevOps: con espacios de nombres como docker y k8s, el modelo desambigua herramientas homonimas entre servidores y reduce el riesgo de ejecutar la accion equivocada.
- Guardrail de entrada en pipelines de agentes: combinado con su capa determinista, filtra peticiones irrelevantes o ambiguas antes de llegar a un modelo mayor, reduciendo coste y latencia.
- Enrutamiento bilingue en entornos EN/ZH: util en equipos o productos con usuarios en ambos idiomas, donde el modelo mantiene la coherencia de ejecucion entre idiomas.
- Prototipado rapido de agentes: su tamano reducido y su licencia permisiva permiten iterar localmente sin coste de API.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor del modelo (no verificados de forma independiente). Se evaluaron 960 casos held-out: 600 de BFCL v3 estratificado y 360 del conjunto bilingue SwiftMCP-Live-MCP-360 sobre 10 servidores MCP simulados.

| Metrica | SwiftMCP-1.7B (+Guardrail+1Shot) | SwiftMCP-1.7B (Standalone) | Qwen3-1.7B (base nativo) |
|---|---|---|---|
| BFCL-600 Overall Accuracy (System + 1-Shot Guardrail) | 71,67 % | No disponible | No disponible |
| BFCL-600 Overall Accuracy (Standalone JSON) | No disponible | 71,33 % | No disponible |
| BFCL AST Function-Call Accuracy | 80,00 % | No disponible | No disponible |
| BFCL Irrelevance Abstention Accuracy | 78,33 % | No disponible | No disponible |
| Live-MCP-360 Overall Accuracy | 92,78 % | 93,06 % | 77,50 % |
| Live MCP Execution Equivalence (EX) | 98,85 % | 98,85 % | 83,46 % |
| English MCP Execution (EN EX) | 98,46 % | 98,46 % | 84,62 % |
| Chinese Cross-Lingual MCP Execution (ZH EX) | 99,23 % | 99,23 % | 82,31 % |
| Same-Domain Namespace Collision Trap EX | 100,00 % | 100,00 % | No disponible (dato truncado) |
| Missing-Parameter Clarification F1 | 62,07 % | No disponible | No disponible |
| Strict JSON Contract Compliance | 99,72 % | No disponible | No disponible |

El autor declara un indice compuesto Pareto de 82,03 y una tasa de fuga de marcadores de posicion del 0,00 % y de falso rechazo del 0,77 %.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-1.7B en precision completa ocupa aproximadamente 3,4 GB en bf16; con cuantizacion de 8 bits baja a unos 1,7-1,8 GB y en 4 bits a alrededor de 1,0-1,2 GB. El adaptador LoRA anade una cantidad marginal.
- El autor menciona un "tier residente sidecar" de aproximadamente 1,03 GB, coherente con un despliegue cuantizado de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia cuantizada. Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con PEFT. La familia ofrece variantes GGUF para llama.cpp y Ollama.
- Latencia y throughput: no se proporcionan cifras de throughput en la informacion disponible. El autor declara que el guardrail opera por debajo de 0,1 ms en p50 y que el formato sin etiquetas think reduce la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-1.7B-LoRA | 1,7B (LoRA sobre Qwen3-1.7B) | No disponible | Enrutamiento MCP y function calling bilingue | Apache-2.0 | Hugging Face (LoRA y GGUF) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la informacion | Modelo generalista con tool calling nativo | Apache-2.0 | Hugging Face |
| SwiftMCP-4B / 8B (misma familia) | 4B / 8B | No disponible | Misma tarea, mayor capacidad | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros para establecer una comparacion independiente con otras familias especializadas en function calling de tamano similar.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo "verified: false" en el model-index).
- El modelo solo soporta ingles y chino; no se declara soporte de castellano, por lo que su uso en espanol no esta validado.
- La clarificacion de parametros ausentes tiene un F1 de 62,07 %, notablemente inferior al resto de metricas, lo que indica margen de mejora en ese escenario.
- Es un adaptador especializado en enrutamiento de herramientas; no debe emplearse como asistente conversacional generalista ni para generacion de codigo o razonamiento abierto.
- La calidad depende de la precision del catalogo de herramientas y del contrato JSON que se le proporcione; esquemas mal definidos degradaran el rendimiento.
- Riesgo de alucinacion en campos no cubiertos por el entrenamiento; la capa de guardrail mitiga parte del problema pero no lo elimina.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3-1.7B y de los datasets de entrenamiento antes de un despliegue en produccion.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face del adaptador LoRA: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Variante GGUF 1.7B: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Variante 4B GGUF: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Variante 4B LoRA: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Variante 8B GGUF: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Variante 8B LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio GitHub del proyecto: https://github.com/2422725977/swift-mcp
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
