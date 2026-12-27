# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit

## Resumen
Agent-Venus-35BA3B-LayerFit-MLX-2.5bit es una cuantizacion en formato MLX de 2,5 bits del modelo Agent-Venus-35BA3B, desarrollado por el Venus Team de Ant Group (publicado bajo la organizacion inclusionAI) y cuantizado por NetProjects. El modelo base es un ajuste fino completo de Qwen/Qwen4-35B-A3B orientado a tareas de agente: uso de herramientas, manejo de ficheros, navegador y aplicaciones de escritorio, con entrada de texto e imagen. La arquitectura es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token.

Esta build concreta resuelve el problema de ejecutar el modelo en Apple Silicon con memoria limitada: reduce la descarga a 27,8 GB y mantiene en 8 bits las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections), mientras que los expertos enrutados se cuantizan a 2 bits (16 de sus 120 matrices de pesos quedan a 3 bits). La tabla de n-gramas de 12,8 GB se guarda a 4 bits y puede mapearse en memoria.

Su relevancia actual radica en que permite inferencia local de un modelo especializado en computer use y tool calling en Macs con Apple Silicon, con un MTP head incluido y unos numeros declarados por el editor de la cuantizacion de 72,8 % de acuerdo top-1 en texto y codigo y 85,4 % en respuestas de chat respecto a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal, expertos compartidos y hyper-connections; incluye MTP head |
| Parametros totales | 35B (modelo base Agent-Venus-35BA3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits efectivos: 8 bits en rutas siempre activas (atencion, atencion lineal, expertos compartidos, hyper-connections), 2 bits en expertos enrutados (16 de 120 matrices a 3 bits) y 4 bits en la tabla de n-gramas de 12,8 GB |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento
El modelo base Agent-Venus-35BA3B es un ajuste fino completo de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Incorpora rutas de atencion lineal, expertos compartidos y hyper-connections, y dispone de un MTP (multi-token prediction) head. Soporta entrada de texto e imagen mediante pipeline image-text-to-text.

La cuantizacion de esta build fue realizada por NetProjects el 27 de diciembre de 2026 a partir de la revision `b462b7c093d38d35e2fb877cf90a160667fc4a34` de los pesos originales. El redondeo utiliza una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B y la receta LayerFit (https://github.com/internet-projects/layerfit). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo original en la informacion proporcionada.

## Capacidades
- Generacion de texto y respuestas conversacionales en ingles y chino.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, con soporte para el uso de los resultados de las herramientas en el mismo turno.
- Computer use: uso de aplicaciones de escritorio y entorno grafico con el conjunto de 19 herramientas de Agent-Venus.
- Razonamiento multi-paso para tareas de agente.
- Niveles de esfuerzo de razonamiento configurables (`reasoning_effort`: `low`, `high`, `xhigh`; por defecto `xhigh`).
- Generacion con el MTP head incluido.
- Generacion estructurada mediante xgrammar (segun las dependencias del runner incluido).

## Casos de uso
- Automatizacion de escritorio: el modelo puede operar aplicaciones de escritorio mediante los 19 tools de Agent-Venus, orientado a tareas de computer use evaluadas en OSWorld-Verified.
- Agentes de terminal: integrado como modelo de razonamiento en flujos de comandos y shell, con el respaldo de su puntuacion en Terminal-Bench 2.1 (86,7 en el modelo completo).
- Asistente de herramientas MCP: uso en entornos con servidores MCP para invocacion de tools encadenadas, donde el modelo base obtiene 85,7 en MCP-Atlas.
- Ejecucion local en Mac: inferencia privada en Apple Silicon con oMLX o el runner offline `run_qwen4.py`, sin enviar datos a servicios externos.
- Analisis de imagenes en local: consultas sobre capturas de pantalla o imagenes usando el pipeline image-text-to-text.
- Generacion y resolucion de problemas matematicos basicos: el editor reporta 45 de 50 respuestas correctas en GSM8K con thinking desactivado y muestreo greedy.
- Automatizacion de tareas ofimaticas multi-paso: combinacion de lectura de ficheros, uso de herramientas y razonamiento encadenado con esfuerzo configurable.

## Benchmarks y rendimiento
Los datos publicados corresponden al modelo completo (no a esta cuantizacion) y a metricas de fidelidad de la cuantizacion reportadas por el editor.

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de sus 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual (media de 10 benchmarks) | 81,6 | 77,7 |

| Prueba de fidelidad de cuantizacion | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 72,8 % | 0,446 |
| Respuestas de chat (12 prompts) | 451 | 85,4 % | 0,401 |

Ademas, el editor reporta 45 de 50 respuestas correctas en GSM8K (thinking desactivado, muestreo greedy) sobre las mismas 50 preguntas que sus conversiones GGUF. Los resultados comparativos de los benchmarks de capacidad son cifras del editor del modelo original, no de esta build.

## Requisitos de hardware
- Descarga: 27,8 GB de pesos en el repositorio.
- Plataforma: exclusivamente Apple Silicon (formato MLX).
- El editor no indica cifras de memoria maxima requerida; se recomienda revisar el ajuste `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX para Macs con menos memoria.
- La tabla de n-gramas de 12,8 GB puede mapearse en memoria, lo que reduce la presion efectiva de RAM.
- El editor sugiere la build de 3 bits si el Mac dispone de 3 GB adicionales, por ser mas fiel al original.
- Despliegue: oMLX (probado con la version 0.8.7, usando el runtime Qwen4 de la instalacion de Homebrew) o el runner offline `run_qwen4.py` incluido.
- Dependencias declaradas para el runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento clave |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-LayerFit-MLX-2.5bit (esta build) | 35B MoE, 3B activos | no disponible | Apache 2.0 | MLX safetensors | Acuerdo top-1 del 72,8 % (texto y codigo) y 85,4 % (chat) frente al BF16 original |
| Agent-Venus-35BA3B (original BF16) | 35B MoE, 3B activos | no disponible | Apache 2.0 | safetensors BF16 | OSWorld-Verified 83,1; SkillsBench 69,9; MCP-Atlas 85,7 |
| Agent-Venus-35BA3B LayerFit MLX 3-bit | 35B MoE, 3B activos | no disponible | Apache 2.0 | MLX safetensors | Segun el editor, claramente mas fiel al original; requiere 3 GB mas de memoria |
| Agent-Venus-35BA3B GGUF | 35B MoE, 3B activos | no disponible | Apache 2.0 | GGUF | Para llama.cpp; incluye fichero de imagen |
| Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | Apache 2.0 | safetensors BF16 | OSWorld-Verified 61,2; SkillsBench 58,9; MCP-Atlas 83,0 |

## Limitaciones y advertencias
- La cuantizacion a 2,5 bits degrada la fidelidad: acuerdo top-1 del 72,8 % en texto y codigo frente al BF16 original, con KL media de 0,446; conviene elegir la build de 3 bits si la memoria lo permite.
- Los benchmarks de capacidad publicados corresponden al modelo original y no a esta build.
- Alcance de ejecucion limitado exclusivamente a Apple Silicon (formato MLX); no sirve directamente para GPUs NVIDIA ni para llama.cpp.
- Idiomas soportados unicamente ingles y chino; no se indica soporte de castellano.
- Para computer use el modelo requiere los 19 tools de Agent-Venus y su CUA skill; el editor advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo.
- El esfuerzo de razonamiento por defecto es `xhigh`, lo que puede aumentar la latencia si no se ajusta a `low`.
- Riesgo de alucinacion y sesgos: no se han publicado datos especificos en la informacion disponible.
- Licencia Apache 2.0 compatible con uso comercial, pero el modelo no esta afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo de Qwen; LayerFit es una marca registrada de NetProjects.
- Fecha futura de creacion (27 de diciembre de 2026) y ausencia de validacion independiente de la cuantizacion en el momento de redactar la ficha.

## Enlaces
- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit
- Modelo base Agent-Venus-35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Pagina de evaluacion del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B#evaluation
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4 en oMLX: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Herramientas de escritorio de Agent-Venus (tools.json): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- CUA skill de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Otras builds de la misma serie: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Cuantizacion equivalente de Qwen4: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- NetProjects: https://netprojects.com
