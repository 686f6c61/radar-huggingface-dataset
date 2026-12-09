# xiain/SwiftMCP-4B-GGUF

## Resumen

SwiftMCP-4B-GGUF es la versión cuantizada en formato GGUF de SwiftMCP-4B, un modelo de lenguaje especializado en enrutamiento de herramientas (tool routing) y function calling para agentes locales que emplean el Model Context Protocol (MCP). Lo desarrolla el usuario xiain y parte de Qwen/Qwen3-4B-Instruct-2507 como modelo base, sobre el que se aplica un ajuste fino con RPO-DPO (rpo_alpha=0.50). Su propósito es resolver los fallos típicos de los modelos pequeños de tool calling en producción: invención de parámetros ausentes, rechazo excesivo ante parámetros opcionales, colisiones de espacio de nombres entre servidores MCP concurrentes y bucles infinitos de reejecución tras una llamada a herramienta.

El modelo tiene 4.022.468.096 parámetros en un transformer denso (no MoE), soporta inglés y chino, y se distribuye bajo licencia Apache-2.0. Está pensado para integrarse en Dify, n8n, Ollama y llama.cpp, con un contrato JSON estricto y un guardrail determinista de cuatro capas que el autor sitúa por debajo de 1 ms en p50. La model card menciona una ventana de contexto de 256K como "sweet spot", aunque la longitud exacta no se detalla de forma independiente.

Su relevancia actual radica en que ofrece una alternativa local y de bajo coste para orquestación de agentes con múltiples servidores MCP, con métricas declaradas de abstinencia ante irrelevancia (87,5 %) y cumplimiento estricto de contrato JSON (100 %), sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), ajuste fino RPO-DPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K segun la model card (no verificado de forma independiente) |
| Tipos de cuantizacion | GGUF; se menciona Q4_K_M en el ejemplo de Ollama; no se detalla el conjunto completo |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 6,8 GB); existe un repositorio hermano en formato LoRA/PEFT |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parámetros construido sobre Qwen3-4B-Instruct-2507, con plantilla ChatML pura y sin las etiquetas think que añaden latencia en el modelo base. El ajuste fino emplea RPO-DPO con rpo_alpha=0.50, orientado específicamente a tareas de enrutamiento de herramientas y ejecución de llamadas. Los datasets citados en la model card son Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2.

La innovación principal es el tratamiento de los cuatro modos de fallo habituales: transición a `action="clarify"` con enumeración de `missing_params` cuando faltan datos, entrenamiento con tripletes contrastivos de frontera para evitar rechazos ante campos opcionales, desambiguación de espacios de nombres entre servidores MCP hermanos (por ejemplo `github__` frente a `gitlab__`) y terminación nativa de turnos de observación con `action="direct_reply"`. Además, incorpora un guardrail determinista de cuatro capas que bloquea llamadas duplicadas con el mismo par (herramienta, argumentos canónicos) y un mecanismo de autorreparación en un solo intento (1-shot self-repair). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de enrutamiento de herramientas.
- Function calling y tool calling con contrato JSON estricto (100 % de cumplimiento declarado).
- Soporte nativo de Model Context Protocol (MCP) con múltiples servidores concurrentes (20-32 esquemas según la model card).
- Enrutamiento con desambiguación de espacios de nombres entre servidores hermanos.
- Clarificación de parámetros ausentes con F1 de 86,08 % y sin fugas de marcadores de posición.
- Terminación de bucles post-herramienta mediante `action="direct_reply"` y bloqueo determinista de llamadas duplicadas.
- Capacidades multilingües limitadas a inglés y chino, con ejecución MCP cruzada en chino (96,15 % EX).
- Integración declarada con Dify, n8n, Ollama y llama.cpp.

## Casos de uso

- Orquestación de agentes MCP locales: el modelo actúa como router entre 20-32 servidores MCP concurrentes, desambiguando herramientas con espacios de nombres solapados, lo que lo hace adecuado para entornos de desarrollo con GitHub, GitLab y Jira simultáneos.
- Automatización de flujos en n8n y Dify: se integra como nodo de decisión de herramientas con contrato JSON estricto, reduciendo fallos de parseo en pipelines de automatización.
- Asistente de operaciones con Docker y Kubernetes: distingue entre herramientas de ambos dominios (`docker__` frente a `k8s__`) y evita ejecutar acciones destructivas cuando faltan parámetros, solicitando aclaración en su lugar.
- Atención al cliente con herramientas de backend: ante una petición incompleta, transiciona a `action="clarify"` y enumera los parámetros faltantes en el idioma del usuario, en lugar de inventar identificadores de pedido o correos.
- Despliegue en local con Ollama o llama.cpp: al ser un GGUF de 4B, puede ejecutarse en hardware de consumo para prototipos de agentes sin enviar datos a la nube.
- Guardrail de seguridad en pipelines de agentes: la capa 4 bloquea llamadas duplicadas y el modelo se abstiene ante peticiones irrelevantes (87,5 % de precisión de abstención), útil como filtro previo a la ejecución de herramientas.
- Evaluación y benchmarking de agentes bilingües EN/ZH: sirve como referencia para medir ejecución MCP en ambos idiomas con el conjunto SwiftMCP-Live-MCP-360.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | SwiftMCP-4B (+guardrail+1shot) | SwiftMCP-4B (standalone) | Qwen3-4B-Instruct-2507 (Track 1 nativo) |
|---|---|---|---|---|
| BFCL-600 | Precision global (System + 1-Shot Guardrail) | 79,83 % | no disponible | no disponible |
| BFCL-600 | Precision global (JSON standalone) | no disponible | 80,67 % | no disponible |
| BFCL | Precision AST de llamada a funcion | 83,50 % | no disponible | no disponible |
| BFCL | Precision de abstencion ante irrelevancia | 87,50 % | no disponible | no disponible |
| Live-MCP-360 | Precision global | 96,94 % | 96,94 % | 75,28 % |
| Live-MCP-360 | Equivalencia de ejecucion (EX) | 98,08 % | no disponible | no disponible |
| Live-MCP-360 | Ejecucion MCP cruzada en chino (ZH EX) | 96,15 % | no disponible | no disponible |
| Live-MCP-360 | Trampa de colision de espacio de nombres | 100,00 % | no disponible | no disponible |
| Live-MCP-360 | F1 de clarificacion de parametros ausentes | 86,08 % | no disponible | no disponible |
| Live-MCP-360 | Cumplimiento estricto de contrato JSON | 100,00 % | no disponible | no disponible |

La model card cita una mejora de +21 puntos en precision global de Live-MCP-360 frente al modelo base, y un compuesto Pareto de 89,87. El resto de métricas del model-index aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada: un GGUF de 4B en Q4_K_M ocupa aproximadamente 2,5-3 GB; en Q8 ronda los 4,5 GB. El repositorio completo pesa 6,8 GB, lo que sugiere que incluye varias cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para cuantizaciones de 4-5 bits.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/xiain/SwiftMCP-4B-GGUF:Q4_K_M`), y presumiblemente vLLM o TGI si se dispone de los pesos en safetensors del repositorio LoRA o del modelo base fusionado; no se confirma compatibilidad explícita con vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona un guardrail de cuatro capas por debajo de 1 ms en p50, pero no ofrece cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-4B-GGUF | 4,02B | 256K (declarado) | Tool routing MCP, EN/ZH | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Modelo generalista con tool calling nativo | Apache-2.0 | Hugging Face |
| SwiftMCP-1.7B-GGUF | 1,7B | no disponible | Misma familia, menor tamaño | Apache-2.0 | GGUF en Hugging Face |
| SwiftMCP-8B-GGUF | 8B | no disponible | Misma familia, mayor tamaño | Apache-2.0 | GGUF en Hugging Face |

La comparación directa con alternativas de otros autores especializadas en function calling no está disponible en la información proporcionada. Dentro de la propia familia SwiftMCP, el 4B ocupa el punto intermedio entre el 1,7B y el 8B.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano, por lo que su uso en español no está validado.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La ventana de contexto de 256K aparece en la model card pero no se confirma con documentación técnica independiente.
- Riesgo de alucinación en parámetros mitigado pero no eliminado: la F1 de clarificación es del 86,08 %, no del 100 %.
- El guardrail determinista y el mecanismo de autorreparación forman parte del stack de despliegue descrito por el autor; su comportamiento fuera de ese stack (por ejemplo, en vLLM puro) no está documentado.
- El modelo está especializado en enrutamiento de herramientas; su rendimiento en generación de texto general, código o matemáticas no se reporta y probablemente sea inferior al del modelo base sin ajustar.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las licencias de los datasets de ajuste fino citados en la model card.
- El repositorio tiene pocas descargas (345) y ningún "like" en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio LoRA hermano: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Variante 1.7B GGUF: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Variante 1.7B LoRA: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Variante 8B GGUF: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Variante 8B LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Demo interactiva: https://huggingface.co/spaces/xiain/targeted-slms-playground
- Benchmarks SLM Suite: https://huggingface.co/spaces/xiain/targeted-slm-benchmarks
