# xiain/SwiftMCP-8B-GGUF

## Resumen

SwiftMCP-8B-GGUF es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, especializado en el enrutamiento de herramientas y en el protocolo MCP (Model Context Protocol). Lo desarrolla el usuario xiain y se distribuye en formato GGUF cuantizado para su uso local con llama.cpp y Ollama. El modelo resuelve un problema muy concreto en produccion: los modelos pequenos de tool calling fallan al inventar parametros obligatorios ausentes, al rechazar opcionalidades, al confundir herramientas de servidores distintos con nombres solapados y al entrar en bucles infinitos de re-ejecucion tras una observacion de herramienta.

La propuesta del autor es un enrutador determinista de cuatro capas con auto-reparacion de un solo intento y aclaracion de parametros faltantes. Sobre el papel, el modelo no genera llamadas a herramientas con placeholders inventados: cuando falta un dato, transita a una accion de aclaracion, enumera los parametros ausentes y formula una pregunta al usuario en su idioma. Esto lo hace especialmente interesante para orquestadores de agentes locales como Dify, n8n u Ollama, donde la fiabilidad del contrato JSON importa mas que la creatividad del modelo.

El modelo tiene 8.190.735.360 parametros (8B), licencia Apache-2.0, soporte bilingue ingles-chino y se apoya en Qwen3-8B como base. La ficha se centra en la version GGUF, aunque el autor publica tambien el adaptador LoRA y variantes de 1.7B y 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con fine-tuning RPO-DPO (rpo_alpha=0.50) |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M en el ejemplo de Ollama; el resto de niveles no se detalla) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 13,7 GB); existe adaptador LoRA en repo hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only con plantilla ChatML pura. El autor indica que el ajuste se realizo con RPO-DPO (rpo_alpha=0.50), una variante de DPO con regularizacion, y que el resultado alcanza un "Pareto Composite" de 90,90. La model card insiste en que se mantiene la plantilla ChatML sin la etiqueta think de Qwen3, de modo que se elimina la latencia asociada al modo de razonamiento extendido del modelo base.

El entrenamiento se apoya en cuatro datasets de function calling: Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2. La model card menciona ademas tripletas contrastivas de frontera para distinguir entre parametros obligatorios y opcionales, y ejemplos de colision de espacios de nombres entre servidores MCP del mismo dominio (github frente a gitlab frente a jira, docker frente a k8s). El numero total de tokens de entrenamiento no se especifica. La innovacion tecnica declarada es el guardrail determinista de cuatro capas con latencia inferior a 5 ms (p50 inferior a 0,1 ms en la capa 4), que bloquea llamadas duplicadas y valida el contrato JSON antes de ejecutar la herramienta.

## Capacidades

- Generacion de texto y enrutamiento de herramientas en formato JSON estricto (100% de cumplimiento del contrato declarado por el autor).
- Function calling y tool calling con esquemas MCP, incluyendo 20-32 esquemas concurrentes en el escenario de prueba.
- Aclaracion de parametros faltantes: transita a una accion de aclaracion, enumera los parametros ausentes y pregunta al usuario en su idioma (F1 de 88,31% en el benchmark propio).
- Abstenerse ante peticiones irrelevantes o fuera de dominio (90,83% de precision de absteccion en BFCL).
- Desambiguacion de espacios de nombres entre servidores MCP solapados (100% declarado en la trampa de colision).
- Terminacion de bucles post-herramienta mediante la accion direct_reply y bloqueo determinista de llamadas duplicadas.
- Auto-reparacion de un solo intento (1-shot self-repair) cuando la primera llamada no cumple el contrato.
- Capacidades multilingues limitadas a ingles y chino.
- Integracion declarada con Dify, n8n, Ollama y llama.cpp.

## Casos de uso

- Orquestacion de agentes MCP locales: el modelo actua como enrutador entre varios servidores MCP (por ejemplo, uno de GitHub y otro de Jira) y elige la herramienta correcta sin confundir espacios de nombres, lo que lo hace adecuado para entornos de desarrollo con muchas herramientas registradas.
- Atencion al cliente con herramientas transaccionales: cuando el usuario pide cancelar un pedido sin dar el identificador, el modelo no inventa un order_id, sino que responde con una aclaracion y enumera los datos que faltan, lo que reduce cancelaciones erroneas en produccion.
- Automatizacion de flujos en n8n o Dify: el modelo se conecta como nodo de decision que traduce lenguaje natural a una llamada de herramienta valida, y el guardrail de cuatro capas evita que una llamada mal formada llegue al nodo de ejecucion.
- Agentes de operaciones con Docker y Kubernetes: la desambiguacion entre herramientas de dominios parecidos (docker frente a k8s) permite usar un unico modelo para enrutar acciones de infraestructura sin que se ejecute el comando equivocado.
- Asistentes de back-office bilingues ingles-chino: equipos con documentacion y usuarios en ambos idiomas pueden usar el mismo modelo para generar llamadas a herramientas y aclaraciones en el idioma del usuario.
- Control de bucles en pipelines de agentes: el modelo termina de forma nativa los turnos de observacion de herramienta con direct_reply y bloquea re-ejecuciones duplicadas, lo que resulta util en pipelines de CI/CD o de monitorizacion donde un bucle infinito dispara costes.
- Evaluacion y test de contratos de herramientas: el cumplimiento estricto de JSON y la absteccion ante peticiones irrelevantes permiten usar el modelo como generador de casos de prueba para validar esquemas de herramientas antes de desplegarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). La evaluacion cubre 960 casos retenidos: 600 prompts estratificados de BFCL v3 y 360 casos bilingues del conjunto propio SwiftMCP-Live-MCP-360 sobre 10 servidores MCP simulados.

| Benchmark | SwiftMCP-8B (+guardrail+1shot) | SwiftMCP-8B (standalone) | Qwen3-8B (nativo) |
|---|---|---|---|
| Live-MCP-360 Overall Accuracy | 97,50% | 97,50% | 76,94% |
| Live-MCP Execution Equivalence (EX) | 100,00% | 100,00% | 83,46% |
| English MCP Execution (EN EX) | 100,00% | 100,00% | 83,85% |
| Chinese Cross-Lingual MCP Execution (ZH EX) | 100,00% | 100,00% | no disponible |
| Same-Domain Namespace Collision Trap EX | 100,00% | 100,00% | no disponible |
| Missing-Parameter Clarification F1 | 88,31% | 88,31% | no disponible |
| Strict JSON Contract Compliance | 100,00% | 100,00% | no disponible |
| BFCL-600 Overall Accuracy (System + 1-Shot Guardrail) | 81,17% | 80,67% | no disponible |
| BFCL AST Function-Call Accuracy | 86,50% | 86,50% | no disponible |
| BFCL Irrelevance Abstention Accuracy | 90,83% | 90,83% | no disponible |

El autor declara ademas un "Pareto Composite" de 90,90 y una latencia del guardrail inferior a 5 ms, con p50 inferior a 0,1 ms en la capa 4. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 8B en GGUF, una cuantizacion Q4_K_M ocupa aproximadamente 4,5-5 GB de pesos; Q5_K_M en torno a 5,5-6 GB; Q8_0 cerca de 8,5-9 GB. La informacion proporcionada no detalla los niveles de cuantizacion disponibles ni los tamanos exactos por fichero.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090 para uso local; A100 o H100 para despliegues con concurrencia. El modelo cabe en GPU de consumo con cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M, y con 12 GB o mas para mayor margen de contexto.
- Opciones de despliegue: llama.cpp, Ollama (el autor da el comando ollama run hf.co/xiain/SwiftMCP-8B-GGUF:Q4_K_M), y por la etiqueta endpoints_compatible tambien endpoints compatibles con la API de Hugging Face. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: el autor declara latencia del guardrail inferior a 5 ms y p50 inferior a 0,1 ms en la capa 4; no se aportan cifras de tokens por segundo ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-8B-GGUF | 8B | no disponible | Enrutador MCP con guardrail y aclaracion | Apache-2.0 | Hugging Face (GGUF y LoRA) |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo generalista con tool calling nativo | Apache-2.0 | Hugging Face |
| SwiftMCP-4B-GGUF | 4B | no disponible | Misma familia, menor tamano | Apache-2.0 | Hugging Face |
| SwiftMCP-1.7B-GGUF | 1,7B | no disponible | Misma familia, orientado a dispositivos modestos | Apache-2.0 | Hugging Face |

La comparativa directa con otros enrutadores MCP especializados no esta disponible en la informacion proporcionada. Frente a Qwen3-8B, el autor reporta una mejora de 20,56 puntos en Live-MCP-360 y de 16,54 puntos en equivalencia de ejecucion.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en la model-index).
- El soporte linguistico se limita a ingles y chino; no se declara castellano ni otros idiomas, por lo que las aclaraciones y respuestas en espanol no estan garantizadas.
- El modelo esta especializado en enrutamiento de herramientas; su rendimiento en generacion abierta, razonamiento general o matematicas no se documenta y probablemente sea inferior al de Qwen3-8B sin ajustar.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar escenarios con historiales largos o muchos esquemas de herramientas simultaneos.
- El guardrail determinista de cuatro capas forma parte del ecosistema del autor (repositorio swift-mcp); usarlo fuera de ese entorno requiere reimplementar la logica de validacion.
- Riesgo de alucinacion en dominios fuera del entrenamiento y en esquemas de herramientas muy alejados de los datasets usados (ToolACE, APIGen, xLAM, Glaive).
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las licencias de los datasets de entrenamiento por si imponen restricciones adicionales.
- El numero de descargas (321) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA hermano: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Variante 4B GGUF: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Variante 4B LoRA: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Variante 1.7B GGUF: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Variante 1.7B LoRA: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Space de benchmarks interactivos: https://huggingface.co/spaces/xiain/targeted-slm-benchmarks
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset APIGen function calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xLAM irrelevance: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset Glaive function calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function-Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
