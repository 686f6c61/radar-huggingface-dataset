# xiain/SwiftMCP-8B-GGUF

## Resumen

SwiftMCP-8B-GGUF es una cuantización GGUF del modelo SwiftMCP-8B, un ajuste fino de Qwen3-8B orientado específicamente al enrutamiento de herramientas y al uso del Model Context Protocol (MCP) en entornos locales. Lo desarrolla el usuario xiain y se distribuye con licencia Apache-2.0, manteniendo la compatibilidad con el ecosistema Qwen3. El modelo resuelve cuatro problemas típicos de los modelos pequeños de tool calling en producción: invención de parámetros obligatorios ausentes, rechazo excesivo ante parámetros opcionales, colisiones de nombres entre servidores MCP concurrentes y bucles infinitos de reejecución tras una llamada a herramienta.

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.190.735.360 parámetros, con una ventana de contexto que hereda del modelo base. Sobre esa base se aplicó un ajuste fino con datos de function calling (ToolACE, APIGen, xLAM irrelevance, Glaive Function Calling v2) y un proceso de optimización descrito como RPO-DPO con rpo_alpha=0.50. La model card declara un compuesto Pareto de 90,90 y resultados propios en BFCL v3 y en un conjunto bilingüe de ejecución MCP en vivo.

La relevancia actual viene del auge de los agentes locales que orquestan herramientas mediante MCP en plataformas como Dify, n8n, Ollama o llama.cpp. SwiftMCP-8B se posiciona como un router determinista y bilingüe (inglés y chino) que reduce la latencia y las alucinaciones en ese tipo de pipelines, con un guardrail de cuatro capas declarado por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo incluye pesos cuantizados; niveles concretos no disponibles) |
| Idiomas soportados | inglés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parámetros. Sobre esa base se realizó un ajuste fino supervisado y una etapa de preferencias descrita como RPO-DPO con rpo_alpha=0.50, orientada a corregir los modos de fallo del tool calling en modelos pequeños. Los datos de entrenamiento declarados incluyen Team-ACE/ToolACE, argilla/apigen-function-calling, MadeAgents/xlam-irrelevance-7.5k y glaiveai/glaive-function-calling-v2, con especial énfasis en ejemplos de irrelevancia (para abstenerse cuando no procede llamar a una herramienta) y en tripletes contrastivos de frontera para parámetros opcionales.

La innovación principal es el tratamiento determinista del ciclo de vida de la llamada a herramienta. El modelo introduce acciones explícitas como `clarify` (enumera los parámetros faltantes y pregunta al usuario), `direct_reply` (cierra el turno tras una observación de herramienta sin reejecutar) y un contrato JSON estricto. La model card menciona además un guardrail de cuatro capas con latencia declarada inferior a 0,1 ms en p50 y una capacidad de autorreparación en un solo intento (1-Shot Self-Repair). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino con plantilla ChatML.
- Function calling y tool calling con contrato JSON estricto (100,00 % de cumplimiento declarado).
- Enrutamiento entre múltiples servidores MCP concurrentes (la model card cita 20-32 esquemas simultáneos).
- Desambiguación de colisiones de espacio de nombres entre servidores del mismo dominio (por ejemplo, `github__` frente a `gitlab__` frente a `jira__`).
- Clarificación de parámetros faltantes: transita a `action="clarify"` enumerando los campos ausentes en lugar de inventar valores (F1 de 88,31 % declarado, 0,00 % de fuga de marcadores de posición).
- Abstención ante solicitudes irrelevantes: 90,83 % de precisión declarada en el conjunto de irrelevancia de BFCL.
- Terminación de bucles post-herramienta mediante `action="direct_reply"` y bloqueo determinista de llamadas duplicadas.
- Autorreparación en un solo intento ante respuestas malformadas.
- Integración declarada con Dify, n8n, Ollama y llama.cpp.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido; el autor indica que el modelo usa ChatML puro sin sobrecarga de latencia por etiquetas think.

## Casos de uso

- Orquestación de agentes MCP locales: el modelo recibe los esquemas de varios servidores MCP y decide qué herramienta invocar, resolviendo colisiones de nombres entre servidores del mismo dominio. Es adecuado porque su entrenamiento se centró específicamente en ese escenario y declara un 100 % de equivalencia de ejecución en el conjunto Live-MCP-360.
- Automatización de flujos en n8n y Dify: se puede desplegar como nodo de decisión que traduce lenguaje natural a llamadas de herramienta dentro de un workflow, con contrato JSON estricto que evita fallos de parseo en los nodos posteriores.
- Asistentes de atención al cliente con herramientas: cuando el usuario no proporciona un identificador de pedido o un correo, el modelo pasa a `clarify` y solicita el dato exacto en lugar de inventarlo, lo que reduce errores en sistemas transaccionales.
- Enrutamiento de operaciones de infraestructura: con servidores MCP de Docker y Kubernetes concurrentes, el modelo desambigua `docker__` frente a `k8s__` y evita llamadas destructivas por confusión de espacio de nombres.
- Despliegue en local con Ollama o llama.cpp: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin GPU de centro de datos, lo que encaja en equipos que necesitan un router de herramientas sin enviar datos a la nube.
- Agentes bilingües inglés-chino: pipelines que atienden a usuarios en ambos idiomas y necesitan que la clarificación y la ejecución de herramientas funcionen de forma equivalente (la model card declara 100 % de EX en chino).
- Guardrail de agentes existentes: el modelo puede actuar como capa de validación previa que decide si una petición requiere herramienta, debe aclararse o debe responderse directamente, aprovechando su precisión de abstención del 90,83 %.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Métrica | SwiftMCP-8B (+guardrail +1-shot) | SwiftMCP-8B (standalone) | Qwen3-8B (nativo) |
|---|---|---|---|
| Live-MCP-360 precisión global | 97,50 % | 97,50 % | 76,94 % |
| Live-MCP equivalencia de ejecución (EX) | 100,00 % | 100,00 % | 83,46 % |
| Ejecución MCP en inglés (EN EX) | 100,00 % | 100,00 % | 83,85 % |
| Ejecución MCP en chino (ZH EX) | 100,00 % | 100,00 % | 83,08 % |
| Trampa de colisión de espacio de nombres (EX) | 100,00 % | 100,00 % | 100,00 % |
| F1 de clarificación de parámetros faltantes | 88,31 % | no disponible | no disponible |
| BFCL-600 precisión global (sistema + guardrail 1-shot) | 81,17 % | no disponible | no disponible |
| BFCL-600 precisión global (JSON standalone) | no disponible | 80,67 % | no disponible |
| BFCL AST precisión de llamada a función | 86,50 % | no disponible | no disponible |
| BFCL precisión de abstención ante irrelevancia | 90,83 % | no disponible | no disponible |
| Cumplimiento estricto del contrato JSON | 100,00 % | no disponible | no disponible |

El conjunto de evaluación declarado comprende 960 casos retenidos: 600 prompts estratificados de BFCL v3 y 360 casos bilingües de SwiftMCP-Live-MCP-360 sobre 10 servidores MCP simulados con estado.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB en cuantización de 4 bits, 8-9 GB en 8 bits y aproximadamente 16 GB en FP16 para los 8,19 mil millones de parámetros (estimación a partir del tamaño, no confirmada en la información disponible).
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 4080 o RTX 3090 para uso individual en FP16 o cuantización alta.
- GPU de consumo: sí cabe en GPUs de consumo con 12 GB o más en cuantizaciones de 4-8 bits; en 8 GB podría requerir cuantización agresiva y offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; la model card menciona también integración con Dify y n8n. No se confirma soporte de vLLM o TGI para el formato GGUF.
- Latencia y throughput: no disponibles de forma independiente. El autor declara latencias inferiores a 0,1 ms en p50 para el guardrail de cuatro capas y ausencia de sobrecarga por etiquetas think, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftMCP-8B-GGUF | 8,19 B | no disponible | Router MCP y tool calling bilingüe | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3-8B | 8,19 B | no disponible | Modelo generalista con tool calling nativo | Apache-2.0 | Hugging Face |
| SwiftMCP-4B-GGUF | no disponible | no disponible | Router MCP, variante menor de la misma familia | Apache-2.0 | Hugging Face (GGUF) |
| SwiftMCP-1.7B-GGUF | no disponible | no disponible | Router MCP, variante mínima de la misma familia | Apache-2.0 | Hugging Face (GGUF) |

La comparación directa con alternativas de otros autores (por ejemplo, modelos especializados en function calling de tamaño similar) no está disponible en la información proporcionada. Los datos de rendimiento frente a Qwen3-8B son los declarados por el autor en su propia evaluación.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano u otros idiomas no está evaluado y puede degradarse.
- La longitud de contexto no se especifica en la información disponible; conviene consultar la model card de Qwen3-8B para el límite del modelo base.
- El ajuste está muy especializado en enrutamiento de herramientas y MCP; su rendimiento en generación abierta, razonamiento general o matemáticas puede ser inferior al del Qwen3-8B original.
- El guardrail de cuatro capas y la autorreparación en un intento forman parte de un pipeline descrito por el autor; su comportamiento exacto depende de la implementación que lo acompañe y no solo de los pesos.
- Riesgo de alucinación en dominios fuera del tool calling: aunque el modelo declara 0,00 % de fuga de marcadores de posición en parámetros, no hay evaluación de alucinación en texto libre.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las licencias de los datasets de entrenamiento citados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SwiftMCP-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub: https://github.com/2422725977/swift-mcp
- Variante LoRA: https://huggingface.co/xiain/SwiftMCP-8B-LoRA
- Variante 4B GGUF: https://huggingface.co/xiain/SwiftMCP-4B-GGUF
- Variante 4B LoRA: https://huggingface.co/xiain/SwiftMCP-4B-LoRA
- Variante 1.7B GGUF: https://huggingface.co/xiain/SwiftMCP-1.7B-GGUF
- Variante 1.7B LoRA: https://huggingface.co/xiain/SwiftMCP-1.7B-LoRA
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset APIGen function calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset xLAM irrelevance: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset Glaive Function Calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
