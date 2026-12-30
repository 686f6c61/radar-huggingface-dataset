# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit

## Resumen

Agent-Venus-35BA3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por el equipo Venus de Ant Group (inclusionAI). Es un ajuste fino completo de Qwen4-35B-A3B orientado a tareas de agente: uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio, con entrada de texto e imagen.

La ficha corresponde a la cuantización de 4 bits en formato MLX realizada por NetProjects (Paris Michalas) para Apple Silicon, con el recetario LayerFit. El repositorio ocupa 35,2 GB y mantiene en 8 bits las rutas siempre activas (atención, atención lineal, expertos compartidos, hyper-connections), mientras que los expertos enrutados y la tabla de n-gramas de 12,8 GB se cuantizan a 4 bits.

Es relevante porque lleva capacidades de computer use y tool calling a equipos Mac con memoria unificada, con una fidelidad declarada del 87,1 % de acuerdo top-1 en texto y código y del 94,9 % en respuestas de chat respecto a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4-35B-A3B, con atención, atención lineal y hyper-connections |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (rutas siempre activas en 8-bit, expertos enrutados y tabla de n-gramas en 4-bit); existen builds LayerFit MLX de 2.5, 3, 5, 6 y 8 bits y una versión GGUF |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx`; también disponible en GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B de parámetros totales y 3B activos por token, que incluye atención lineal además de atención estándar, expertos compartidos y hyper-connections. Agent-Venus-35BA3B es un ajuste fino completo sobre Qwen4-35B-A3B realizado por el equipo Venus de Ant Group para trabajo de agente con herramientas, ficheros, navegadores y aplicaciones de escritorio. Incluye cabeza MTP (multi-token prediction) y entrada multimodal de texto e imagen.

La cuantización de esta build, hecha el 27 de diciembre de 2026 sobre la revisión `b462b7c093d38d35e2fb877cf90a160667fc4a34` de inclusionAI/Agent-Venus-35BA3B, aplica la receta LayerFit con una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B. Las rutas siempre activas se mantienen en 8 bits y los expertos enrutados pasan a 4 bits; la tabla de n-gramas de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo original.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo configurable (`low`, `high`, `xhigh`; por defecto `xhigh`).
- Comprensión de imágenes (pipeline `image-text-to-text`).
- Tool calling y function calling, con uso del resultado de la herramienta.
- Computer use: manejo de aplicaciones de escritorio mediante el conjunto de 19 herramientas de Agent-Venus y la skill CUA del proyecto.
- Trabajo con ficheros, navegadores y terminal (Terminal-Bench 2.1 evaluado por el editor).
- Razonamiento multi-paso para agentes.
- Multilingüe limitado a inglés y chino.
- Cabeza MTP incluida en la build.
- Decodificación especulativa mediante la tabla de n-gramas cuantizada.

## Casos de uso

- Automatización de escritorio en macOS: con las 19 herramientas de escritorio de Agent-Venus y la skill CUA, el modelo puede ejecutar tareas de computer use (OSWorld-Verified 83,1 en el original) desde un Mac con memoria unificada mediante oMLX.
- Agentes de terminal y operaciones: Terminal-Bench 2.1 de 86,7 en el modelo original lo hace adecuado para agentes que ejecutan comandos, editan ficheros y verifican resultados en entornos de desarrollo.
- Integración con servidores MCP: MCP-Atlas de 85,7 permite usarlo como planificador de llamadas a herramientas en pipelines de agentes con múltiples servidores MCP.
- Asistente de código con imágenes: al aceptar texto e imagen, puede revisar capturas de pantalla de errores o diagramas junto con el código para proponer correcciones.
- Atención al cliente en inglés y chino: conversaciones multi-turno con tool calling para consultar sistemas internos; el contexto exacto no está publicado, por lo que conviene validar la longitud de ventana antes de desplegar.
- Evaluación de agentes en investigación: la fidelidad del 94,9 % en respuestas de chat y 47/50 en GSM8K con pensamiento desactivado permiten usarlo como aproximación local de bajo coste al modelo BF16 en experimentos de agentes.
- Generación de acciones GUI en entornos controlados: útil para prototipar agentes de navegador o escritorio en Apple Silicon antes de pasar a GPUs de datacenter.

## Benchmarks y rendimiento

Puntuaciones publicadas por el equipo Venus para el modelo original (no para esta build cuantizada):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual, media de 10 benchmarks | 81,6 | 77,7 |

Fidelidad de esta build MLX 4-bit frente a los pesos BF16 originales, con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 87,1 % | 0,080 |
| Respuestas de chat (12 prompts) | 451 | 94,9 % | 0,072 |

Matemáticas: 47 de 50 respuestas correctas en las mismas 50 preguntas de GSM8K que los ficheros GGUF de NetProjects, con pensamiento desactivado y muestreo greedy.

## Requisitos de hardware

- Repositorio de 35,2 GB en disco; la tabla de n-gramas de 12,8 GB puede mapearse en memoria, lo que reduce la RAM residente necesaria.
- Diseñado para Apple Silicon con el runtime Qwen4 de oMLX (probado con oMLX 0.8.7, instalado vía Homebrew) o con el runner offline incluido `run_qwen4.py`.
- En Macs con menos memoria unificada, oMLX ofrece las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar partes a SSD.
- No se especifica el mínimo de memoria unificada; con 35,2 GB de pesos conviene partir de equipos con al menos 48-64 GB de memoria unificada, aunque la cifra exacta no está publicada.
- No está pensado para GPUs NVIDIA; para ese caso existe la build GGUF de NetProjects para llama.cpp.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (original BF16) | 35B totales / 3B activos | No disponible | OSWorld-Verified 83,1; MCP-Atlas 85,7 | Apache 2.0 | Hugging Face (inclusionAI) |
| Agent-Venus-35BA3B LayerFit MLX 4-bit (esta build) | 35B / 3B activos, 4-bit | No disponible | 87,1 % top-1 y 47/50 GSM8K frente al BF16 | Apache 2.0 | Hugging Face (netprojects) |
| Qwen4-35B-A3B | 35B / 3B activos | No disponible | OSWorld-Verified 61,2; MCP-Atlas 83,0 | Apache 2.0 | Hugging Face (Qwen) |
| Agent-Venus-35BA3B GGUF | 35B / 3B activos, cuantizado | No disponible | Misma familia, para llama.cpp | Apache 2.0 | Hugging Face (netprojects) |

## Limitaciones y advertencias

- Solo inglés y chino; no hay soporte declarado de español.
- La longitud de contexto no está publicada en la información disponible.
- Las puntuaciones de benchmarks corresponden al modelo original en BF16, no a esta build cuantizada; la pérdida medida es de aproximadamente 13 puntos de acuerdo top-1 en texto y código.
- Para computer use, el equipo Venus advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo; hay que proporcionar las 19 herramientas de escritorio y la skill CUA en cada petición.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas específicas.
- El ajuste fino está orientado a agentes; el comportamiento en tareas conversacionales generales puede diferir del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero NetProjects no está afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo Qwen; LayerFit es marca registrada de NetProjects.
- Requiere el runtime Qwen4 de oMLX; no funciona con versiones estándar de llama.cpp ni con MLX-LM sin soporte específico de Qwen4.
- La build depende de versiones concretas de dependencias (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`).

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit
- Modelo base original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Herramientas de escritorio de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Build MLX 3-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit
- Build MLX 2.5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4-35B-A3B LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
