# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit

## Resumen

Agent-Venus-35BA3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por el Venus Team de Ant Group como ajuste completo de Qwen/Qwen4-35B-A3B orientado a tareas de agente: uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio, con entrada de texto e imagen. Esta ficha describe la variante cuantizada a 5 bits en formato MLX publicada por NetProjects (Paris Michalas), pensada para ejecutarse en Apple Silicon.

La build emplea la receta LayerFit de NetProjects: los caminos siempre activos (expertos compartidos y hyper-connections) se mantienen en 8 bits, la atención y la atención lineal se cuantizan entre 6 y 8 bits por capa, los expertos enrutados pasan a 5 bits y la tabla n-gram de 15,4 GB también se guarda a 5 bits con posibilidad de mapearse en memoria. El repositorio ocupa 41,9 GB e incluye texto, imagen, tool calling y la cabeza MTP.

Su relevancia actual radica en que ofrece un modelo de agente con puntuaciones publicadas muy altas en OSWorld-Verified (83,1) y MCP-Atlas (85,7) en un formato ejecutable en Macs con memoria unificada, con métricas de fidelidad frente al BF16 original (90,6 % de acuerdo top-1 en texto y código, 95,8 % en respuestas de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atención lineal y atención estándar, hyper-connections y cabeza MTP; cuantización LayerFit por capas |
| Parametros totales | 35B (35BA3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (routed experts y tabla n-gram), 6-8 bits (atención y atención lineal), 8 bits (expertos compartidos y hyper-connections); existen builds 2.5, 3, 4, 6 y 8 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`), 41,9 GB en el repo; también hay build GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros con 3B activos por token, derivado de Qwen/Qwen4-35B-A3B. Agent-Venus-35BA3B es un ajuste completo (full fine-tune) de ese modelo realizado por el Venus Team de Ant Group para trabajo de agente con herramientas, ficheros, navegadores y aplicaciones de escritorio, y admite entrada de texto e imagen. La arquitectura combina atención estándar y atención lineal, expertos enrutados y compartidos, hyper-connections y una cabeza MTP (multi-token prediction). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La build de NetProjects no es un reentrenamiento: es una cuantización LayerFit aplicada a los pesos originales (revisión `b462b7c093d38d35e2fb877cf90a160667fc4a34`), con una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B para decidir el redondeo. Los expertos enrutados y la tabla n-gram de 15,4 GB se guardan a 5 bits, mientras que las rutas siempre activas permanecen a 8 bits y la atención se reparte entre 6 y 8 bits según la capa. La tabla n-gram puede mapearse en memoria, lo que reduce la presión sobre la RAM unificada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`; el valor por defecto del modelo es `xhigh`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Tool calling y function calling, con soporte explícito para el protocolo MCP (MCP-Atlas).
- Uso de ordenador (computer use): el modelo está entrenado para operar escritorio con un conjunto de 19 herramientas de escritorio propias de Agent-Venus.
- Tareas de terminal y manejo de ficheros (Terminal-Bench 2.1, SkillsBench).
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingües limitadas a inglés y chino.
- Cabeza MTP incluida en la build.
- Ajuste de esfuerzo de razonamiento por petición mediante `chat_template_kwargs` con `reasoning_effort`.

## Casos de uso

- Automatización de escritorio y computer use: el modelo puede ejecutar tareas sobre aplicaciones de escritorio si se le proporcionan las 19 definiciones de herramientas de Agent-Venus y la skill CUA; su puntuación de 83,1 en OSWorld-Verified lo hace adecuado para agentes que operan interfaces gráficas.
- Agentes conectados a servidores MCP: con 85,7 en MCP-Atlas, encaja en orquestadores que descubren y llaman herramientas remotas vía Model Context Protocol en flujos de trabajo empresariales.
- Asistente de terminal y automatización de ficheros: su rendimiento en Terminal-Bench 2.1 (86,7) permite usarlo como agente que interpreta comandos, edita ficheros y ejecuta tareas de shell en pipelines de desarrollo.
- Atención al cliente con acceso a herramientas: combinando tool calling y entrada de imagen (capturas, documentos escaneados) puede resolver consultas multi-turno que requieran consultar sistemas internos.
- Análisis de capturas y documentos: al aceptar imagen y texto, sirve para extraer información de pantallazos o formularios y encadenar acciones posteriores con herramientas.
- Ejecución local en Mac para desarrollo y prototipado de agentes: la build MLX 5 bits permite probar flujos de agente en Apple Silicon sin depender de APIs externas, con fidelidad del 90,6 % top-1 frente al BF16 en texto y código.
- Evaluación de seguridad de agentes: los datos publicados de seguridad conductual (81,6 de media en 10 benchmarks) permiten usarlo como referencia en estudios de comportamiento de agentes.

## Benchmarks y rendimiento

Datos publicados por el editor del modelo original (Agent-Venus-35BA3B, no esta build cuantizada):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual (media de 10 benchmarks) | 81,6 | 77,7 |

Fidelidad de esta build MLX 5 bits frente al BF16 original (mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 90,6 % | 0,045 |
| Respuestas de chat (12 prompts) | 451 | 95,8 % | 0,035 |

En matemáticas, la build obtiene 48 de 50 respuestas correctas sobre las mismas 50 preguntas de GSM8K usadas en los ficheros GGUF de NetProjects, con thinking desactivado y muestreo greedy.

## Requisitos de hardware

- Diseñada para Apple Silicon (MLX); el tamaño del repositorio es de 41,9 GB, por lo que se necesita memoria unificada suficiente para los pesos más la caché KV y la tabla n-gram (15,4 GB, mapeable en memoria).
- No está pensada para GPU NVIDIA; para ese entorno existe la build GGUF de NetProjects para llama.cpp.
- Opciones de despliegue: servidor oMLX (probado con oMLX 0.8.7, runtime Qwen4 de la instalación de Homebrew) o el runner offline incluido `run_qwen4.py`.
- En Macs con menos memoria, oMLX ofrece los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar parte de los expertos a SSD.
- Dependencias del runner: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- VRAM/RAM estimada, GPU recomendadas, latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (MLX 5 bits, esta build) | 35B totales / 3B activos | no disponible | OSWorld 83,1; MCP-Atlas 85,7 (modelo original) | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | OSWorld 61,2; MCP-Atlas 83,0 | Apache 2.0 | Hugging Face |
| Agent-Venus-35BA3B GGUF (NetProjects) | 35B totales / 3B activos | no disponible | Mismo modelo base, cuantización GGUF | Apache 2.0 | Hugging Face |
| Otras builds LayerFit MLX (2.5, 3, 4, 6 y 8 bits) | 35B totales / 3B activos | no disponible | Mismo modelo base, distinta precisión | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo cubre inglés y chino; no hay soporte declarado de español.
- La longitud de contexto no está documentada en la información disponible.
- Las métricas de benchmarks corresponden al modelo original en BF16, no a esta build cuantizada; la cuantización introduce degradación (90,6 % de acuerdo top-1 en texto y código).
- Para computer use, el editor advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo; es necesario proporcionar las 19 herramientas de escritorio y la skill CUA de Agent-Venus.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados en la información disponible.
- Restricción de plataforma: la build MLX solo se ejecuta en Apple Silicon; para otros entornos hay que usar la build GGUF.
- El modelo está pensado para agentes con acceso a herramientas y escritorio, lo que implica riesgos operativos si se le conceden permisos amplios; se recomienda sandboxing.
- Licencia Apache 2.0 permite uso comercial, pero NetProjects no está afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo de Qwen; LayerFit es marca registrada de NetProjects.

## Enlaces

- Build MLX 5 bits: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- oMLX: https://github.com/jundot/omlx
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Herramientas de escritorio (OSWorld-Verified): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Build GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Otras builds MLX: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit, https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Build MLX 5 bits de Qwen4: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
