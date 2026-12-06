# xiain/SwiftMCP-1.7B-GGUF

## Resumen

SwiftMCP-1.7B-GGUF es un modelo de lenguaje especializado en enrutamiento de herramientas (tool routing) y function calling para agentes locales, desarrollado por xiain como un fine-tuning del modelo base Qwen/Qwen3-1.7B. Se distribuye en formato GGUF cuantizado, pensado para su uso con llama.cpp, Ollama, Dify y n8n en el contexto del Model Context Protocol (MCP). Su proposito no es la generacion de texto generalista, sino actuar como enrutador determinista y bilingue (ingles y chino) que decide que herramienta invocar, con que argumentos y cuando pedir aclaracion al usuario.

El modelo aborda cuatro modos de fallo tipicos de los modelos pequenos en produccion: alucinacion de parametros obligatorios ausentes, rechazo excesivo ante parametros opcionales, confusion entre esquemas de herramientas con espacios de nombres solapados (por ejemplo, github frente a gitlab) y bucles infinitos de reejecucion tras una observacion de herramienta. Con 1.720.574.976 parametros reales y aproximadamente 1,03 GB de huella residente en su tier cuantizado, esta pensado como sidecar local de baja latencia junto a un modelo principal de mayor tamano.

La relevancia actual del modelo radica en su enfoque en la fiabilidad del contrato JSON y en la clarificacion de parametros faltantes, capacidades que suelen descuidarse en modelos pequenos. Su licencia Apache-2.0 y su compatibilidad con endpoints estandar lo hacen desplegable en infraestructura propia sin dependencias de proveedores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3), con plantilla ChatML pura y sin etiquetas think |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples; el autor cita un tier residente de ~1,03 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo con safetensors de referencia del modelo base; el artefacto distribuido es GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only, y se ajusta mediante PEFT LoRA (existe un repositorio hermano SwiftMCP-1.7B-LoRA) con una receta que el autor denomina WARP80, compuesta por un 80 por ciento de SFT y un 20 por ciento de RPO-DPO. La plantilla es ChatML pura y el autor declara explicitamente la ausencia de etiquetas think para evitar latencia adicional, lo que lo diferencia del comportamiento por defecto de la familia Qwen3.

El entrenamiento combina varios conjuntos de datos orientados a function calling: Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k (para aprender a abstenerse ante consultas irrelevantes) y glaiveai/glaive-function-calling-v2. Ademas, el autor menciona tripletas contrastivas de frontera para distinguir entre parametros opcionales y obligatorios, y un entrenamiento especifico para desambiguar espacios de nombres entre servidores MCP hermanos. La innovacion destacable es la capa de guardrail determinista de cuatro niveles, con latencia declarada inferior a 0,1 ms en p50 (inferior a 5 ms en el conjunto), que bloquea llamadas duplicadas y valida el contrato JSON antes de la ejecucion.

## Capacidades

- Enrutamiento de herramientas y function calling con salida JSON estricta (99,72 por ciento de cumplimiento del contrato JSON declarado por el autor).
- Clarificacion de parametros faltantes: transiciona a `action="clarify"`, enumera los parametros ausentes y formula una pregunta de seguimiento en el idioma del usuario (F1 de 62,07 por ciento, sin filtracion de marcadores de posicion).
- Abtencion ante consultas irrelevantes (78,33 por ciento en BFCL de irrelevancia), evitando invocaciones innecesarias.
- Desambiguacion de espacios de nombres entre servidores MCP concurrentes (20 a 32 esquemas), con 100 por ciento de acierto declarado en la trampa de colision de dominio.
- Terminacion de bucles tras observaciones de herramienta mediante `action="direct_reply"` y bloqueo determinista de llamadas duplicadas en la cuarta capa del guardrail.
- Autoreparacion en un solo intento (1-shot self-repair) ante respuestas mal formadas.
- Capacidades bilingues ingles-chino, incluyendo ejecucion MCP cruzada en chino (99,23 por ciento declarado).
- Integracion con Dify, n8n, Ollama y llama.cpp como sidecar local.
- No dispone de vision, audio ni modo de razonamiento extendido declarado.

## Casos de uso

- Enrutador de herramientas en agentes MCP locales: el modelo recibe el catalogo de herramientas de varios servidores MCP y decide cual invocar y con que argumentos, aprovechando su 98,85 por ciento de equivalencia de ejecucion declarada en Live-MCP-360.
- Sidecar de function calling en Dify o n8n: se despliega junto a un modelo generativo mayor para que este ultimo redacte la respuesta mientras SwiftMCP se encarga de la llamada estructurada, reduciendo coste y latencia.
- Guardrail de llamadas destructivas: antes de ejecutar una herramienta con efectos secundarios, el modelo detecta parametros ausentes y solicita aclaracion en lugar de inventar identificadores o comodines.
- Atencion al cliente con agentes multi-turno: gestiona la transicion entre conversacion y llamada a herramienta, pidiendo datos faltantes al usuario en su idioma.
- Automatizacion de operaciones DevOps: desambigua herramientas de dominios solapados (docker frente a k8s, github frente a gitlab) en pipelines con multiples servidores MCP concurrentes.
- Asistente de escritorio o edge con Ollama: su huella residente de aproximadamente 1,03 GB permite ejecutarlo en equipos sin GPU dedicada como enrutador de herramientas de bajo consumo.
- Evaluacion y pruebas de contratos de herramientas: sirve como referencia para validar esquemas JSON y detectar ambiguedades en el diseno de APIs antes de conectar agentes reales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | SwiftMCP-1.7B (+guardrail+1shot) | SwiftMCP-1.7B (standalone) | Qwen3-1.7B (nativo) |
|---|---|---|---|
| Live-MCP-360 exactitud global | 92,78 % | 93,06 % | 77,50 % |
| Live-MCP equivalencia de ejecucion (EX) | 98,85 % | 98,85 % | 83,46 % |
| MCP en ingles (EN EX) | 98,46 % | 98,46 % | 84,62 % |
| MCP cruzado en chino (ZH EX) | 99,23 % | 99,23 % | 82,31 % |
| Trampa de colision de espacio de nombres | 100,00 % | 100,00 % | 100,00 % |
| BFCL-600 exactitud global (sistema + guardrail) | 71,67 % | 71,33 % | no disponible |
| BFCL AST exactitud de llamada | 80,00 % | no disponible | no disponible |
| BFCL abtencion ante irrelevancia | 78,33 % | no disponible | no disponible |
| F1 de clarificacion de parametros faltantes | 62,07 % | no disponible | no disponible |
| Cumplimiento estricto del contrato JSON | 99,72 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,03 GB en el tier cuantizado residente citado por el autor; las cuantizaciones de mayor precision requeriran entre 2 y 3,5 GB segun el tipo GGUF elegido.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 estan sobredimensionadas para este tamano y solo se justifican por concurrencia.
- Cabe en GPU consumer y en CPU: si, es uno de sus objetivos de diseno.
- Opciones de despliegue: llama.cpp, Ollama, Dify, n8n y endpoints compatibles; el repo esta etiquetado como endpoints_compatible.
- Latencia y throughput: el autor declara menos de 0,1 ms en p50 para la capa de guardrail de cuatro niveles y menos de 5 ms en el conjunto; no se publican cifras de throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-1.7B-GGUF | 1,72 B | no disponible | Enrutamiento MCP y function calling bilingue | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible | Modelo generalista con tool calling nativo | Apache-2.0 | safetensors y GGUF |
| SwiftMCP-4B-GGUF (misma familia) | no disponible | no disponible | Enrutamiento MCP, mayor capacidad | Apache-2.0 | GGUF en Hugging Face |
| SwiftMCP-8B-GGUF (misma familia) | no disponible | no disponible | Enrutamiento MCP, mayor capacidad | Apache-2.0 | GGUF en Hugging Face |

La comparacion directa con el modelo base Qwen3-1.7B muestra una mejora declarada de 15,28 puntos en la exactitud global de Live-MCP-360 y de 15,39 puntos en equivalencia de ejecucion. Frente a las variantes 4B y 8B de la misma familia, la version 1.7B prioriza huella y latencia sobre capacidad bruta.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado para generacion de texto generalista ni para razonamiento abierto; su uso fuera del enrutamiento de herramientas producira resultados pobres.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano, por lo que su uso en conversaciones en espanol requerira un modelo principal que gestione el dialogo.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben tratarse como indicativos hasta su reproduccion independiente.
- El F1 de clarificacion de parametros faltantes (62,07 por ciento) deja margen de error: en produccion conviene acompanar la decision con validacion de esquema en el orquestador.
- La longitud de contexto no esta documentada, lo que impide planificar el numero maximo de esquemas de herramientas concurrentes con garantias.
- Riesgo de alucinacion residual en identificadores y valores de parametros, mitigado pero no eliminado por el guardrail.
- Aunque la licencia es Apache-2.0, el modelo base Qwen3-1.7B impone sus propias condiciones; conviene revisarlas antes de un uso comercial a gran escala.
- El modelo se publica con cero descargas y cero likes en el momento de la ficha, por lo que no existe aun validacion de la comunidad.
- La capa de guardrail determinista y el mecanismo de autoreparacion forman parte del ecosistema del autor (repositorio GitHub); su uso standalone no reproduce necesariamente las cifras con guardrail.

## Enlaces

- Hugging Face: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio LoRA hermano: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Variante 4B GGUF: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Variante 4B LoRA: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Variante 8B GGUF: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Variante 8B LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset apigen-function-calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xlam-irrelevance-7.5k: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function-Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
