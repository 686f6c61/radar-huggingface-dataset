# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit

## Resumen

Agent-Venus-35BA3B-LayerFit-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Agent-Venus-35BA3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado por el Venus Team de Ant Group sobre Qwen4-35B-A3B. El modelo esta especializado en tareas de agente: uso de herramientas, manejo de archivos, navegadores y aplicaciones de escritorio, e incluye entrada de texto e imagen. Esta build, creada por NetProjects (Paris Michalas), adapta los pesos originales para su ejecucion en Apple Silicon mediante la libreria MLX y la receta de cuantizacion LayerFit.

La relevancia de esta ficha radica en que permite ejecutar un modelo agente de 35B (3B activos) en Macs con memoria unificada, algo inviable con los pesos BF16 originales. El paquete incluye la cabeza MTP (multi-token prediction), tool calling, soporte de imagen y un runner offline (`run_qwen4.py`), ademas de integracion con el servidor oMLX. La cuantizacion mantiene las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) en 8 bits y solo los expertos enrutados en 4 bits, con una matriz de importancia calibrada sobre el propio modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (expertos enrutados en 4-bit; rutas criticas en 8-bit) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 35,2 GB de descarga |
| Modelo base | inclusionAI/Agent-Venus-35BA3B (revision b462b7c093d38d35e2fb877cf90a160667fc4a34) |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un fine-tune completo de Qwen/Qwen4-35B-A3B realizado por el Venus Team de Ant Group, orientado a trabajo de agente con herramientas, archivos, navegadores y aplicaciones de escritorio. La arquitectura es un MoE de Qwen4 con 35B de parametros totales y 3B activos por token, e incorpora atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El modelo acepta texto e imagen como entrada.

Esta build concreta no se ha reentrenado: es una cuantizacion de los pesos originales hecha el 27 de diciembre de 2026 con la receta LayerFit de NetProjects. Las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, mientras que los expertos enrutados se cuantizan a 4 bits. Ademas, la tabla de n-gramas de 12,8 GB tambien va en 4 bits y puede mapearse en memoria. El redondeo usa una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort` con valores `low`, `high` y `xhigh`; el modelo usa `xhigh` por defecto).
- Entrada multimodal: texto e imagen (pipeline image-text-to-text).
- Tool calling y function calling, verificado con llamadas estructuradas y uso del resultado de la herramienta.
- Uso de ordenador (computer use): el modelo esta disenado para recibir los 19 tools de escritorio propios de Agent-Venus y la skill CUA.
- Razonamiento en varios pasos y trabajo de agente con archivos, navegadores y aplicaciones de escritorio.
- Matematicas: 47 de 50 respuestas correctas en GSM8K con thinking desactivado y muestreo greedy.
- Capacidades multilingues limitadas a ingles y chino.
- Cabeza MTP (multi-token prediction) incluida para decodificacion especulativa.
- Generacion estructurada mediante xgrammar (dependencia incluida en el runner offline).

## Casos de uso

- Automatizacion de escritorio y computer use: el modelo puede recibir los 19 tools de escritorio de Agent-Venus y la skill CUA para operar aplicaciones nativas; en el benchmark OSWorld-Verified el modelo original reporta 83,1 frente a 61,2 de Qwen4-35B-A3B.
- Agentes con herramientas y MCP: el soporte de tool calling y la puntuacion de 85,7 en MCP-Atlas lo hacen adecuado para agentes que encadenan llamadas a herramientas externas con recuperacion de resultados.
- Automatizacion de terminal y tareas de desarrollo: Terminal-Bench 2.1 del original en 86,7, util para agentes que ejecutan comandos, editan archivos y depuran en entornos controlados.
- Analisis de documentos e imagenes en local: al aceptar texto e imagen, puede procesar capturas de pantalla, diagramas o documentos escaneados en un Mac sin enviar datos a un servicio externo.
- Asistente de codigo en flujos Apple Silicon: con 3B parametros activos por token, es viable ejecutarlo junto a herramientas locales en Macs con memoria unificada para autocompletado, generacion de parches y revision de codigo.
- Agentes de razonamiento largo con control de coste: el parametro `reasoning_effort` permite bajar a `low` para tareas simples y usar `xhigh` en problemas complejos, ajustando latencia segun el caso.
- Evaluacion de comportamiento seguro: el modelo original reporta 81,6 de media en 10 benchmarks de seguridad conductual, util como base para pruebas de prudencia en agentes.

## Benchmarks y rendimiento

Resultados publicados por el equipo Venus para el modelo original (no para esta build cuantizada):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual (media de 10 benchmarks) | 81,6 | 77,7 |

Fidelidad de la cuantizacion frente a los pesos BF16 originales con los mismos token ids:

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 87,1 % | 0,080 |
| Respuestas de chat (12 prompts) | 451 | 94,9 % | 0,072 |

Matematicas: 47 de 50 respuestas correctas en las mismas 50 preguntas de GSM8K que los archivos GGUF del mismo autor, con thinking desactivado y muestreo greedy.

## Requisitos de hardware

- Tamano de descarga del paquete: 35,2 GB. La tabla de n-gramas de 12,8 GB va en 4 bits y puede mapearse en memoria.
- Plataforma objetivo: Apple Silicon con MLX (se probo con oMLX 0.8.7 y el runtime Qwen4 de la instalacion de Homebrew de oMLX).
- VRAM/memoria estimada: no disponible de forma explicita en la informacion proporcionada; por el tamano del paquete, el uso de memoria es del orden de decenas de GB de memoria unificada.
- En Macs mas pequenos se recomiendan los ajustes de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar a SSD parte de las estructuras PLE y offload de expertos.
- Opciones de despliegue: servidor oMLX o runner offline incluido `run_qwen4.py` (requiere transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2 en un entorno propio).
- Existen builds alternativos del mismo autor para otros entornos: MLX 5-bit, MLX 8-bit y GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-LayerFit-MLX-4bit (esta build) | 35B totales / 3B activos | no disponible | Agente, computer use, MLX 4-bit | Apache 2.0 | Hugging Face (netprojects) |
| Agent-Venus-35BA3B (original) | 35B totales / 3B activos | no disponible | Agente, computer use, BF16 | Apache 2.0 | Hugging Face (inclusionAI) |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Modelo base MoE | no disponible | Hugging Face (Qwen) |
| Agent-Venus-35BA3B GGUF (NetProjects) | 35B totales / 3B activos | no disponible | Agente, cuantizacion para llama.cpp | Apache 2.0 | Hugging Face (netprojects) |

En los benchmarks publicados, Agent-Venus-35BA3B supera a Qwen4-35B-A3B en todas las metricas reportadas, con la mayor diferencia en computer use (83,1 frente a 61,2) y SkillsBench (69,9 frente a 58,9).

## Limitaciones y advertencias

- Los benchmarks y las metricas de fidelidad proceden del autor de la model card; los resultados del original se midieron sobre el modelo completo, no sobre esta build cuantizada.
- La cuantizacion 4-bit introduce degradacion medible: 87,1 % de concordancia top-1 en texto plano y codigo frente a BF16.
- Idiomas soportados solo ingles y chino; no hay garantia de calidad en castellano.
- El modelo esta afinado para uso de ordenador con los 19 tools propios de Agent-Venus y la skill CUA; el autor advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo.
- Riesgo de alucinacion en tareas de agente no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero NetProjects no esta afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo Qwen; LayerFit es una marca registrada de NetProjects.
- El despliegue depende de una version concreta de oMLX (0.8.7) y del runtime Qwen4; versiones distintas pueden no ser compatibles.
- No hay datos publicados sobre longitud de contexto, latencia, throughput ni sesgos conocidos en la informacion proporcionada.
- El recuento de parametros (35B totales / 3B activos) no esta verificado por Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX 5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4-35B-A3B LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Definiciones de tools de computer use: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Sitio de NetProjects: https://netprojects.com
