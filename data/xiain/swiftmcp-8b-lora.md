# xiain/SwiftMCP-8B-LoRA

## Resumen

SwiftMCP-8B-LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen3-8B de Alibaba Qwen, desarrollado por el usuario xiain. Su objetivo no es la generacion de texto generalista, sino la especializacion en enrutamiento de herramientas y function calling bajo el protocolo MCP (Model Context Protocol), con enfasis en entornos de agentes locales como Dify, n8n, Ollama o llama.cpp. El modelo se presenta como una solucion bilingue ingles-chino para orquestacion multi-servidor con guardarrailes deterministas.

La propuesta tecnica del autor se centra en eliminar cuatro modos de fallo tipicos en modelos pequenos de tool calling: alucinacion de parametros obligatorios ausentes, sobre-rechazo ante parametros opcionales, colisiones de espacios de nombres entre servidores MCP concurrentes y bucles infinitos de reejecucion tras observar resultados de herramientas. Para ello combina un ajuste fino supervisado con RPO-DPO (rpo_alpha=0.50) sobre Qwen3-8B, un esquema de cuatro capas de guardarrail determinista y un mecanismo de auto-reparacion de un solo disparo.

El adaptador se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors y una variante GGUF publicada en un repositorio hermano. El modelo base Qwen3-8B aporta la arquitectura transformer densa y la ventana de contexto, mientras que el LoRA anade el comportamiento especializado de enrutamiento. Es relevante ahora por la proliferacion de agentes locales que necesitan invocar herramientas de forma fiable sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | GGUF disponible en repositorio hermano (SwiftMCP-8B-GGUF); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros. El ajuste se realizo con una combinacion de RPO-DPO (rpo_alpha=0.50) sobre datos de function calling y enrutamiento de herramientas. Los datasets citados en la model card son Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2, orientados a invocacion de funciones, abstención ante irrelevancia y dialogo de herramientas.

La innovacion principal declarada por el autor es el esquema de cuatro capas de guardarrail determinista con latencia inferior a 5 ms (p50 inferior a 0,1 ms segun la model card) y un mecanismo de auto-reparacion de un solo disparo. El entrenamiento emplea tripletes contrastivos de frontera para distinguir entre parametros obligatorios ausentes (que deben provocar una aclaracion) y parametros opcionales con valor por defecto (que no deben provocar rechazo). El modelo usa plantilla ChatML pura, sin etiquetas think, para evitar la sobrecarga de latencia asociada al modo de razonamiento de Qwen3.

## Capacidades

- Enrutamiento de herramientas y function calling bajo el protocolo MCP, con soporte para multiples servidores concurrentes (hasta 20-32 esquemas segun el autor).
- Transicion a `action="clarify"` cuando faltan parametros obligatorios, enumerando los parametros ausentes y formulando una pregunta de seguimiento en el idioma del usuario.
- Terminacion de turnos de observacion de herramientas mediante `action="direct_reply"`, evitando bucles de reejecucion.
- Desambiguacion de espacios de nombres entre servidores con prefijos solapados (por ejemplo, github frente a gitlab frente a jira).
- Cumplimiento estricto de contrato JSON (100% declarado en la model card).
- Capacidad bilingue ingles-chino, incluida ejecucion MCP cruzada entre idiomas.
- Integracion declarada con Dify, n8n, Ollama y llama.cpp.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Orquestacion de agentes locales multi-servidor: el modelo selecciona la herramienta correcta entre decenas de esquemas MCP concurrentes y desambigua espacios de nombres solapados, adecuado para entornos con servidores de GitHub, GitLab, Jira o Kubernetes simultaneos.
- Asistentes de automatizacion en n8n o Dify: se integra como nodo de enrutamiento que decide que accion invocar y con que argumentos, reduciendo la necesidad de logica condicional manual en los flujos.
- Atencion al cliente con invocacion de herramientas: ante una solicitud incompleta, el modelo pide los datos faltantes en lugar de inventar identificadores, lo que evita operaciones erroneas sobre pedidos o cuentas.
- Despliegue en hardware de consumo mediante GGUF: la variante cuantizada permite ejecutar el enrutador en equipos sin GPU dedicada a traves de Ollama o llama.cpp, manteniendo el comportamiento de tool calling.
- Pipelines de CI/CD con control de acceso: el modelo puede decidir que herramienta de despliegue o consulta invocar y abstenerse cuando la peticion es irrelevante, gracias a su capacidad de abstención ante irrelevancia.
- Agentes bilingues para mercados hispanohablantes y chinos: aunque el soporte declarado es ingles-chino, el enrutamiento estructurado en JSON puede servir de base para interfaces multilingues donde la capa de presentacion traduzca las aclaraciones.
- Guardarrail de seguridad en produccion: las cuatro capas deterministas bloquean llamadas duplicadas y argumentos canonicos repetidos, lo que resulta util como filtro previo a la ejecucion real de herramientas destructivas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | SwiftMCP-8B (+Guardrail+1Shot) | SwiftMCP-8B (Standalone) | Qwen3-8B (base) |
|---|---|---|---|
| Live-MCP-360 Overall Accuracy | 97,50% | 97,50% | 76,94% |
| Live-MCP Execution Equivalence (EX) | 100,00% | 100,00% | 83,46% |
| English MCP Execution (EN EX) | 100,00% | 100,00% | 83,85% |
| Chinese Cross-Lingual MCP (ZH EX) | 100,00% | 100,00% | 83,08% |
| Same-Domain Namespace Trap EX | 100,00% | 100,00% | 100,00% |
| BFCL-600 Overall Accuracy (System + 1-Shot Guardrail) | 81,17% | 80,67% | no disponible |
| BFCL AST Function-Call Accuracy | 86,50% | no disponible | no disponible |
| BFCL Irrelevance Abstention Accuracy | 90,83% | no disponible | no disponible |
| Missing-Parameter Clarification F1 | 88,31% | no disponible | no disponible |
| Strict JSON Contract Compliance | 100,00% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en precision completa (fp16) requiere aproximadamente 16 GB; las variantes cuantizadas GGUF reducen el requisito, aunque los niveles concretos no se detallan en la informacion disponible.
- GPU recomendadas: A100, H100 o RTX 4090 para fp16; GPUs con 8-12 GB de VRAM para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, mediante la variante GGUF en tarjetas como RTX 3060, RTX 4060 o superiores, segun el nivel de cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con PEFT; integracion declarada con Dify y n8n.
- Latencia y throughput: no se publican cifras de throughput. La model card menciona una latencia de guardarrail inferior a 5 ms (p50 inferior a 0,1 ms), pero no la latencia de generacion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-8B-LoRA | 8B (LoRA sobre Qwen3-8B) | no disponible | Enrutamiento MCP y tool calling | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3-8B (base) | 8B | no disponible | Generacion general y razonamiento | Apache-2.0 | Hugging Face |
| SwiftMCP-4B-LoRA | 4B (LoRA) | no disponible | Enrutamiento MCP | Apache-2.0 | Hugging Face |
| SwiftMCP-1.7B-LoRA | 1,7B (LoRA) | no disponible | Enrutamiento MCP | Apache-2.0 | Hugging Face |

Los modelos de la misma familia SwiftMCP (1.7B, 4B y 8B) permiten escalar segun el presupuesto de hardware. No se dispone de datos de benchmarks de las variantes menores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El soporte de idiomas declarado se limita a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; depende del modelo base Qwen3-8B.
- El modelo esta especializado en enrutamiento de herramientas; su calidad como generador de texto generalista puede ser inferior a la del modelo base sin ajustar.
- El esquema de guardarrail determinista y la auto-reparacion forman parte de un stack descrito en la model card; su comportamiento en produccion depende de la implementacion concreta del entorno (Dify, n8n, llama.cpp).
- Riesgo de alucinacion en parametros: aunque el autor declara 0,00% de fuga de marcadores de posicion, no hay verificacion externa.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen3-8B; conviene revisar la licencia del base por si hubiera terminos adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Hugging Face (GGUF): https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Hugging Face (1.7B GGUF): https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Hugging Face (1.7B LoRA): https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Hugging Face (4B GGUF): https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Hugging Face (4B LoRA): https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset apigen-function-calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xlam-irrelevance-7.5k: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function-Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
