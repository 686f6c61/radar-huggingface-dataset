# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit

## Resumen

Agent-Venus-35BA3B-LayerFit-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Agent-Venus-35BA3B, creada por NetProjects (Paris Michalas) para ejecucion en Apple Silicon. El modelo original lo desarrolla el Venus Team de Ant Group como un fine-tune completo de Qwen/Qwen4-35B-A3B, orientado a tareas de agente con herramientas, ficheros, navegador y aplicaciones de escritorio, con entrada de texto e imagen. Es un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token.

La relevancia de esta ficha radica en que permite ejecutar en un Mac con Apple Silicon un modelo de agente de 35B en un espacio de disco de 30,9 GB, manteniendo, segun el autor, un 92,5 % de acuerdo top-1 con los pesos BF16 originales en respuestas de chat y un 81,5 % en texto plano y codigo. Se incluyen entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction). La cuantizacion aplica un esquema mixto por capas: los expertos enrutados a 3 bits, las rutas siempre activas (expertos compartidos e hiperconexiones) a 8 bits, y la atencion y la atencion lineal entre 4 y 8 bits segun la capa; la tabla de n-gramas de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4), transformer con atencion lineal, hiperconexiones y cabecera MTP; cuantizacion MLX por capas |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos enrutados; 4 a 8 bits en atencion y atencion lineal segun capa; 8 bits en expertos compartidos e hiperconexiones; 4 bits en la tabla de n-gramas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Agent-Venus-35BA3B, un fine-tune completo de Qwen/Qwen4-35B-A3B realizado por el Venus Team de Ant Group. Se trata de un modelo de mezcla de expertos con 35B de parametros totales y 3B activos por token, con atencion lineal y mecanismo de hiperconexiones, y con una cabeza MTP para decodificacion especulativa. El modelo acepta texto e imagen como entrada (pipeline image-text-to-text) y esta especializado en uso de herramientas y control de ordenador (computer use).

Esta ficha documenta una cuantizacion posterior, no un entrenamiento nuevo. NetProjects aplico la receta LayerFit con una matriz de importancia recopilada sobre el propio Agent-Venus-35BA3B, partiendo del revision `b462b7c093d38d35e2fb877cf90a160667fc4a34` de los pesos originales, el 27 de diciembre de 2026. La fidelidad reportada frente a los pesos BF16 es de 81,5 % de acuerdo top-1 en 7.488 posiciones de texto y codigo (KL medio top-64 de 0,184) y 92,5 % de acuerdo top-1 en 451 posiciones de respuestas de chat (KL medio top-64 de 0,173). En matematicas, con thinking desactivado y muestreo greedy, obtiene 46 de 50 respuestas correctas en las mismas 50 preguntas de GSM8K usadas en los ficheros GGUF del autor.

## Capacidades

- Generacion de texto, razonamiento y codigo con modo de esfuerzo de razonamiento configurable (`low`, `high`, `xhigh`; el valor por defecto del modelo es `xhigh`).
- Entrada de imagen junto a texto (pipeline image-text-to-text).
- Tool calling y function calling estructurado; incluye la cabeza MTP para decodificacion especulativa.
- Uso de ordenador (computer use): el autor recomienda proporcionar las 19 herramientas de escritorio de Agent-Venus en cada peticion y advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo.
- Razonamiento multi-paso orientado a agentes con manejo de ficheros, navegador y aplicaciones de escritorio.
- Idiomas: ingles y chino (en, zh).
- Compatible con MLX en Apple Silicon mediante oMLX (runtime Qwen4) y un runner offline incluido (`run_qwen4.py`).

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo puede ejecutar tareas sobre aplicaciones de escritorio con las 19 herramientas de Agent-Venus; su puntuacion reportada de 83,1 en OSWorld-Verified frente a 61,2 de Qwen4-35B-A3B lo hace adecuado para agentes de control de interfaz.
- Asistencia de desarrollo en local: integracion en flujos de trabajo de agentes de programacion con tool calling y acceso a ficheros, ejecutando en un Mac sin GPU dedicada gracias al formato MLX de 30,9 GB.
- Automatizacion de terminales y tareas de sistema: la puntuacion de 86,7 en Terminal-Bench 2.1 y el soporte de herramientas permiten usarlo en scripts de administracion y operaciones de CI en local.
- Orquestacion de herramientas MCP: con 85,7 en MCP-Atlas, el modelo encaja en entornos donde un agente debe llamar a servidores MCP y encadenar resultados de multiples herramientas.
- Analisis de capturas de pantalla o imagenes combinado con texto: al aceptar entrada de imagen, sirve para interpretar interfaces, diagramas o documentos visuales y actuar en consecuencia.
- Atencion al cliente y asistencia multilingue en ingles y chino: conversaciones con tool calling para consultar sistemas internos, en despliegue local con oMLX.
- Prototipado de agentes en Apple Silicon: con el runner offline incluido y el servidor oMLX, se pueden probar distintos niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`) para ajustar coste y latencia antes de llevarlo a produccion.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original Agent-Venus-35BA3B (medidos por el editor sobre el modelo completo, no sobre esta cuantizacion):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual, media de 10 benchmarks | 81,6 | 77,7 |

Fidelidad de esta cuantizacion frente a los pesos BF16 originales:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 81,5 % | 0,184 |
| Respuestas de chat (12 prompts) | 451 | 92,5 % | 0,173 |

En GSM8K, 46 de 50 respuestas correctas con thinking desactivado y muestreo greedy, sobre las mismas 50 preguntas usadas en los ficheros GGUF del autor.

## Requisitos de hardware

- Tamano de descarga: 30,9 GB. El tamaño de repositorio no debe usarse para inferir el uso exacto de memoria; la cifra de VRAM o memoria unificada necesaria no esta verificada.
- Plataforma: Apple Silicon (formato MLX). No se indica compatibilidad con GPU NVIDIA ni con CPU x86.
- Cabe en Mac con memoria unificada suficiente para ~31 GB de pesos mas estado de inferencia; oMLX dispone de las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para Macs mas pequenas, segun la guia del autor.
- La tabla de n-gramas de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria, lo que reduce el pico de memoria residente.
- Despliegue: runtime Qwen4 en la instalacion de oMLX por Homebrew (probado con oMLX 0.8.7) o el runner offline incluido `run_qwen4.py`; dependencias indicadas: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2. Existe tambien una version GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-LayerFit-MLX-3bit (esta ficha) | 35B totales / 3B activos, 3-bit mixto | no disponible | 81,5 % acuerdo top-1 con BF16 en texto/codigo; 92,5 % en chat; 46/50 GSM8K | Apache 2.0 | Hugging Face, MLX |
| Agent-Venus-35BA3B (original BF16) | 35B totales / 3B activos | no disponible | OSWorld-Verified 83,1; MCP-Atlas 85,7; Terminal-Bench 2.1 86,7 | Apache 2.0 | Hugging Face (inclusionAI) |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | OSWorld-Verified 61,2; MCP-Atlas 83,0; Terminal-Bench 2.1 85,4 | Apache 2.0 | Hugging Face (Qwen) |
| Agent-Venus-35BA3B LayerFit MLX 4/5/8-bit y GGUF (mismo autor) | 35B totales / 3B activos | no disponible | No se publican cifras de fidelidad en la informacion disponible | Apache 2.0 | Hugging Face, MLX y llama.cpp |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: solo el 81,5 % de acuerdo top-1 con BF16 en texto y codigo y el 92,5 % en chat; el KL medio top-64 es de 0,173-0,184, lo que puede afectar a tareas sensibles a errores.
- Los benchmarks de OSWorld, MCP-Atlas, Terminal-Bench y el resto son cifras del editor sobre el modelo original, no sobre esta cuantizacion; no se ha verificado el rendimiento de esta build en esos benchmarks.
- El modelo solo soporta ingles y chino; no hay datos de otros idiomas.
- La longitud de contexto no esta indicada en la informacion disponible.
- Para computer use se recomienda usar las 19 herramientas de Agent-Venus; las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo.
- Riesgo de alucinacion: no se publican tasas especificas; en modelos de agente con tool calling existe riesgo de llamadas erroneas a herramientas que deben validarse en produccion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios; no esta afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo de Qwen.
- Solo se ha probado en Apple Silicon con oMLX 0.8.7; la compatibilidad con otras versiones o entornos no esta verificada.
- El modelo debe usarse en modo offline o con control de dependencias, ya que el runner indica `HF_HUB_OFFLINE=1` y versiones fijas de transformers, xgrammar, torch y torchvision.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Definecientes de herramientas de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Otras builds del autor: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit , https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4-35B-A3B LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- NetProjects: https://netprojects.com
- Documentacion de agentes de programacion de terceros (GitHub): https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents
