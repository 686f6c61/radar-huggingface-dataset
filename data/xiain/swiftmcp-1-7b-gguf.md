# xiain/SwiftMCP-1.7B-GGUF

## Resumen

SwiftMCP-1.7B-GGUF es un modelo de lenguaje especializado en enrutamiento de herramientas (tool routing) y function calling para agentes locales basados en Model Context Protocol (MCP). Lo desarrolla el usuario xiain como un fine-tuning del modelo base Qwen/Qwen3-1.7B, y se distribuye en formato GGUF cuantizado para su uso con llama.cpp, Ollama y entornos de automatización como Dify o n8n. Su proposito no es la generacion de texto generalista, sino actuar como router determinista de llamadas a herramientas en pipelines de agentes, con un enfoque explicito en eliminar alucinaciones de parametros y bucles de reejecucion.

El modelo aborda cuatro modos de fallo tipicos de los SLM pequenos en produccion: la invencion de parametros obligatorios ausentes (transiciona a una accion de aclaracion en lugar de inventar valores), el rechazo excesivo ante parametros opcionales, la colision de namespaces entre servidores MCP concurrentes (github frente a gitlab, docker frente a k8s) y los bucles infinitos de reejecucion tras una observacion de herramienta. Para ello combina el fine-tuning sobre Qwen3-1.7B con una capa de guardrail determinista de cuatro niveles que el autor situa por debajo de 0,1 ms de latencia p50.

Con 1.720.574.976 parametros y licencia Apache-2.0, el modelo se posiciona como un componente ligero (sidecar) que puede residir junto a un modelo mayor en el mismo host. Declara soporte bilingue ingles-chino y una ventana de contexto heredada de Qwen3-1.7B. Su relevancia actual radica en la adopcion creciente de MCP como estandar de integracion de herramientas y en la necesidad de routers economicos y predecibles que no consuman los recursos de un LLM grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B), fine-tuning SFT + DPO (RPO) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF; se menciona explicitamente Q4_K_M; no se detalla el resto de variantes |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); existe repo hermano en formato PEFT LoRA |
| Tamano del repo | 4,8 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Plantilla de chat | ChatML puro, sin etiquetas think |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se somete a un proceso de ajuste que el autor denomina WARP80, con una mezcla de 0,80 de SFT y 0,20 de RPO-DPO. El entrenamiento se apoya en cuatro datasets publicos de function calling: Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2. El dataset de irrelevancia (xlam-irrelevance) resulta clave para la capacidad de abstenerse cuando la consulta no requiere ninguna herramienta, mientras que los tripletes contrastivos de frontera se emplean para distinguir entre parametros obligatorios ausentes y parametros opcionales con valor por defecto.

La innovacion tecnica principal no reside en la arquitectura del transformer, sino en el contrato de salida y la capa de guardrail. El modelo emite JSON estricto con acciones tipadas (clarify, direct_reply y llamada a herramienta), y el autor reporta un cumplimiento del contrato JSON del 99,72 %. La capa de guardrail de cuatro niveles es determinista, con latencia declarada inferior a 0,1 ms en p50 y menos de 5 ms en el peor caso, y su cuarto nivel bloquea llamadas duplicadas comparando la tupla (herramienta, argumentos canonicos). El modelo usa ChatML puro sin etiquetas think, lo que elimina la latencia asociada al razonamiento extendido de Qwen3.

## Capacidades

- Function calling y tool calling con salida JSON estricta y accion tipada.
- Enrutamiento entre 20 y 32 esquemas MCP concurrentes, con desambiguacion de namespaces solapados (github__, gitlab__, jira__, docker__, k8s__).
- Aclaracion de parametros ausentes: en lugar de inventar valores, emite action="clarify" y enumera missing_params.
- Manejo de parametros opcionales sin rechazos innecesarios (0,77 % de falsos rechazos declarados).
- Terminacion de turnos de observacion de herramienta mediante action="direct_reply", evitando bucles de reejecucion.
- Abstenerse ante consultas que no requieren herramienta (irrelevance abstention).
- Capacidad multilingue limitada a ingles y chino, con ejecucion MCP cruzada en chino del 99,23 % declarada.
- Autoreparacion en un solo intento (1-shot self-repair) sobre la salida previa.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Router de herramientas en agentes MCP locales: el modelo recibe el catalogo de herramientas de varios servidores MCP y decide cual invocar, resolviendo colisiones de namespace entre servidores hermanos con una precision declarada del 100 % en la trampa de colision.
- Automatizacion en Dify y n8n: se integra como nodo de clasificacion y enrutamiento previo a la ejecucion de acciones, con salida JSON validable y bajo coste de inferencia al ser un modelo de 1,7B.
- Asistente de atencion al cliente con herramientas: cuando el usuario no proporciona un identificador de pedido o un correo, el modelo pide la aclaracion exacta en lugar de inventar un valor, lo que evita acciones destructivas sobre sistemas reales.
- Despliegue en el borde o en portatiles: con cuantizacion Q4_K_M y un peso en disco de aproximadamente 1,03 GB en la capa residente, puede ejecutarse en CPU o en GPU de consumo junto a un modelo mayor en el mismo host.
- Guardrail de seguridad en pipelines de agentes: la capa determinista bloquea llamadas duplicadas y valida el contrato JSON antes de ejecutar la herramienta, actuando como filtro entre el LLM generador y los sistemas de backend.
- Enrutamiento bilingue en productos con mercado chino e ingles: el modelo mantiene la ejecucion MCP equivalente en ambos idiomas, lo que permite un unico router para dos locales sin duplicar infraestructura.
- Generacion de llamadas a funciones en entornos de CI/CD: puede integrarse en pipelines para traducir instrucciones en lenguaje natural a invocaciones de herramientas de build, deploy o consulta de estado, con validacion estricta del esquema.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). La evaluacion cubre 960 casos held-out: 600 de BFCL v3 estratificado y 360 de SwiftMCP-Live-MCP-360 (180 en ingles y 180 en chino, sobre 10 servidores MCP simulados con estado).

| Metrica | SwiftMCP-1.7B (+guardrail+1-shot) | SwiftMCP-1.7B (standalone) | Qwen3-1.7B (nativo) |
|---|---|---|---|
| Live-MCP-360 Overall Accuracy | 92,78 % | 93,06 % | 77,50 % |
| Live-MCP Execution Equivalence (EX) | 98,85 % | 98,85 % | 83,46 % |
| BFCL-600 Overall Accuracy (System + 1-shot guardrail) | 71,67 % | 71,33 % | no disponible |
| BFCL AST Function-Call Accuracy | 80,00 % | 80,00 % | no disponible |
| BFCL Irrelevance Abstention Accuracy | 78,33 % | 78,33 % | no disponible |
| Chinese Cross-Lingual MCP Execution (ZH EX) | 99,23 % | 99,23 % | no disponible |
| Same-Domain Namespace Collision Trap EX | 100,00 % | 100,00 % | no disponible |
| Missing-Parameter Clarification F1 | 62,07 % | 62,07 % | no disponible |
| Strict JSON Contract Compliance | 99,72 % | 99,72 % | no disponible |

El autor declara ademas un Pareto Composite de 82,03 para la variante WARP80. La mejora frente al modelo base se concentra en ejecucion MCP (mas de 15 puntos en EX) y en la capacidad de aclaracion de parametros.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M el peso ronda 1,03 GB residente; en FP16 el modelo completo ocupa aproximadamente 3,4 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque para un modelo de este tamano la GPU dedicada no es imprescindible.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (ollama run hf.co/xiain/SwiftMCP-1.7B-GGUF:Q4_K_M), y servidores compatibles con el formato GGUF; el autor menciona compatibilidad con endpoints.
- Latencia y throughput: no se publican cifras de tokens por segundo. La capa de guardrail declara menos de 0,1 ms en p50 y menos de 5 ms en el peor caso para sus cuatro niveles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| SwiftMCP-1.7B-GGUF | 1,72B | no disponible | Router MCP y function calling bilingue | Apache-2.0 | GGUF, LoRA |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | LLM generalista con modo thinking | Apache-2.0 | safetensors, GGUF |
| SwiftMCP-4B-GGUF (misma familia) | no disponible | no disponible | Router MCP, mayor capacidad | Apache-2.0 | GGUF |
| SwiftMCP-8B-GGUF (misma familia) | no disponible | no disponible | Router MCP, mayor capacidad | Apache-2.0 | GGUF |

La comparacion con modelos de proposito general de otros fabricantes no esta disponible en la informacion proporcionada. La alternativa natural dentro del ecosistema es el propio Qwen3-1.7B sin fine-tuning, que obtiene 77,50 % en Live-MCP-360 frente al 92,78 % de SwiftMCP, y las variantes 4B y 8B de la misma familia para escenarios con mayor carga de esquemas.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado para generacion de texto abierta ni para tareas generales de razonamiento; su uso fuera del enrutamiento de herramientas degradara la calidad.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano, por lo que su uso en entornos hispanohablantes requerira evaluacion previa.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; los valores de BFCL y Live-MCP-360 deben tomarse como indicativos.
- La puntuacion de aclaracion de parametros ausentes (F1 de 62,07 %) es la metrica mas debil del conjunto, lo que sugiere margen de mejora en ese escenario.
- La longitud de contexto no se especifica en la informacion disponible; para pipelines con catalogos de herramientas muy extensos conviene verificar el limite real antes de desplegar.
- El guardrail determinista forma parte del flujo recomendado por el autor; usarlo en modo standalone (sin guardrail) reduce ligeramente algunas metricas y elimina la proteccion frente a llamadas duplicadas.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-1.7B conviene revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Riesgo de alucinacion residual en argumentos de herramientas fuera de los esquemas vistos durante el entrenamiento; se recomienda validacion de esquema en el backend antes de ejecutar cualquier accion.

## Enlaces

- Hugging Face: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Repositorio LoRA hermano: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Variante 4B GGUF: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Variante 4B LoRA: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Variante 8B GGUF: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Variante 8B LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Space de benchmarks interactivos: https://huggingface.co/spaces/xiain/targeted-slm-benchmarks
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset apigen-function-calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xlam-irrelevance-7.5k: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
