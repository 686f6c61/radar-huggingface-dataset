# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit

## Resumen

Agent-Venus-35BA3B LayerFit MLX 2.5-bit es una cuantización de 2,5 bits en formato MLX del modelo Agent-Venus-35BA3B, desarrollado por el Venus Team de Ant Group (inclusionAI) y construida por NetProjects para Apple Silicon. El modelo base es un ajuste fino completo de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token, orientado a tareas de agente con herramientas, archivos, navegadores y aplicaciones de escritorio, con entrada de texto e imagen.

Esta build reduce el peso descargable a 27,8 GB manteniendo las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) en 8 bits, los expertos enrutados en 2 bits (16 de sus 120 matrices en 3 bits) y la tabla n-gram de 12,8 GB en 4 bits, mapeada en memoria. Incluye entrada de imagen, tool calling y la cabeza MTP. Es relevante porque permite ejecutar un modelo MoE de 35B orientado a agentes en Macs con memoria unificada, con una fidelidad medida frente al BF16 original del 72,8 % de coincidencia top-1 en texto y código y del 85,4 % en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B, con atención, atención lineal, expertos compartidos y hyper-connections |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2,5 bits (rutas siempre activas en 8 bits, expertos enrutados en 2 bits con 16 de 120 matrices en 3 bits, tabla n-gram de 12,8 GB en 4 bits) |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx) |
| Tamano del repo | 27,8 GB |
| Entrada | Texto e imagen (pipeline image-text-to-text) |
| Modelo base | inclusionAI/Agent-Venus-35BA3B (revisión b462b7c093d38d35e2fb877cf90a160667fc4a34) |
| Fecha de creacion | 27 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B es un ajuste fino completo de Qwen4-35B-A3B realizado por el Venus Team de Ant Group para trabajo de agente con herramientas, archivos, navegadores y aplicaciones de escritorio. La arquitectura es MoE con 35B parámetros totales y 3B activos por token, e incorpora atención lineal, expertos compartidos y hyper-connections. El modelo base Qwen4-35B-A3B fue desarrollado por el equipo Qwen de Alibaba.

La cuantización LayerFit se construyó el 27 de diciembre de 2026 a partir de los pesos originales. El redondeo utiliza una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B. Las rutas siempre activas permanecen en 8 bits, los expertos enrutados se cuantizan a 2 bits con 16 de sus 120 matrices en 3 bits, y la tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. Se incluyen la entrada de imagen, el tool calling y la cabeza MTP. Los detalles del recetario están en el repositorio LayerFit de NetProjects.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh; el valor por defecto del modelo es xhigh).
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado, verificado con una llamada estructurada y uso del resultado de la herramienta.
- Uso de ordenador (computer use) con 19 herramientas de escritorio propias de Agent-Venus (definiciones en tools.json y skill CUA en el repositorio de inclusionAI).
- Razonamiento multi-paso para agentes, con soporte de archivos, navegadores y aplicaciones de escritorio.
- Capacidades multilingües en inglés y chino.
- Modo de razonamiento con etiquetas think y control de esfuerzo mediante `chat_template_kwargs` con `reasoning_effort`.
- Cabeza MTP incluida para decodificación especulativa.

## Casos de uso

- Automatización de escritorio y computer use: con las 19 herramientas de escritorio de Agent-Venus y la skill CUA, el modelo puede operar aplicaciones nativas en macOS, con un rendimiento reportado de 83,1 en OSWorld-Verified en el modelo original.
- Agentes de terminal y línea de comandos: con un rendimiento de 86,7 en Terminal-Bench 2.1 en el modelo original, es adecuado para tareas de automatización de shell y gestión de archivos en entornos de desarrollo.
- Integración con servidores MCP: el modelo obtiene 85,7 en MCP-Atlas en el original, por lo que encaja en pipelines de agentes que consumen herramientas expuestas mediante el protocolo MCP.
- Asistente de código en local para desarrolladores en Mac: la cuantización permite ejecutar el modelo en Apple Silicon sin GPU dedicada, con tool calling para editar archivos y ejecutar comandos.
- Atención al cliente y asistentes conversacionales multilingües (inglés y chino): el modelo mantiene un 85,4 % de coincidencia top-1 con el BF16 original en respuestas de chat, lo que lo hace viable para conversaciones multi-turno.
- Análisis de capturas de pantalla y documentos con imagen: al aceptar entrada de imagen, puede interpretar pantallas de aplicaciones o documentos escaneados dentro de flujos de agente.
- Evaluación de matemáticas y razonamiento estructurado: obtiene 45 de 50 respuestas correctas en GSM8K con razonamiento desactivado y muestreo greedy, útil para tareas de cálculo en local.

## Benchmarks y rendimiento

Resultados reportados por el editor del modelo base (Agent-Venus-35BA3B, medidos sobre el modelo completo en BF16, no sobre esta build):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual, media de 10 benchmarks | 81,6 | 77,7 |

Fidelidad de esta build frente a los pesos BF16 originales, con los mismos token ids:

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 72,8 % | 0,446 |
| Respuestas de chat (12 prompts) | 451 | 85,4 % | 0,401 |

Matemáticas: 45 de 50 respuestas correctas en las mismas 50 preguntas de GSM8K que los archivos GGUF de NetProjects, con razonamiento desactivado y muestreo greedy.

## Requisitos de hardware

- Descarga de 27,8 GB; requiere memoria unificada suficiente en Apple Silicon para cargar los pesos y la tabla n-gram de 12,8 GB (mapeable en memoria).
- Diseñado exclusivamente para Apple Silicon mediante MLX; no está pensado para GPU NVIDIA.
- En Macs con menos memoria pueden usarse las opciones de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, documentadas en la guía de ejecución de Qwen4 de NetProjects.
- Despliegue mediante oMLX (probado con la versión 0.8.7, con el runtime Qwen4 de la instalación de Homebrew) o con el runner offline incluido `run_qwen4.py`.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Latencia y throughput: no disponibles.
- Si hay 3 GB más de memoria disponible, el autor recomienda la build de 3 bits, que se mantiene más cerca del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B LayerFit MLX 2.5-bit (esta build) | 35B totales, 3B activos | No disponible | 72,8 % top-1 en texto/código; 85,4 % en chat frente a BF16 | Apache 2.0 | Hugging Face, MLX |
| Agent-Venus-35BA3B LayerFit MLX 3-bit | 35B totales, 3B activos | No disponible | Más cercano al original que la build de 2,5 bits (sin cifras publicadas) | Apache 2.0 | Hugging Face, MLX |
| Agent-Venus-35BA3B LayerFit MLX 4-bit | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX |
| Agent-Venus-35BA3B GGUF | 35B totales, 3B activos | No disponible | 45/50 en GSM8K (mismo conjunto que esta build) | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B LayerFit MLX 2.5-bit | 35B totales, 3B activos | No disponible | Inferior a Agent-Venus en los benchmarks del editor (ver tabla) | Apache 2.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- La cuantización a 2,5 bits degrada la fidelidad: solo un 72,8 % de coincidencia top-1 en texto y código frente al BF16 original, con una KL media de 0,446; para tareas sensibles a la precisión conviene usar la build de 3 bits o superior.
- Los benchmarks del editor están medidos sobre el modelo BF16 completo, no sobre esta build cuantizada; no deben atribuirse a esta versión.
- El modelo solo soporta inglés y chino; no hay soporte declarado de español.
- Para computer use, el editor advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo; es necesario proporcionar las 19 herramientas de escritorio de Agent-Venus y la skill CUA.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo reporta una media de 81,6 en 10 benchmarks de seguridad conductual en el original, pero no se detallan sesgos específicos.
- La build es específica de Apple Silicon (MLX) y no es portable a otros runtimes sin reconversión; para llama.cpp debe usarse la build GGUF.
- Licencia Apache 2.0, igual que el modelo original; NetProjects no está afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo Qwen.
- LayerFit es una marca registrada de NetProjects.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX 3-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4-35B-A3B LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Recetario LayerFit: https://github.com/internet-projects/layerfit
- oMLX: https://github.com/jundot/omlx
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Herramientas de escritorio (tools.json): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- NetProjects: https://netprojects.com
