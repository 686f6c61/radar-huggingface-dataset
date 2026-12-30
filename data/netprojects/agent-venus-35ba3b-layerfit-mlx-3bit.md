# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit

## Resumen

Agent-Venus-35BA3B LayerFit MLX 3-bit es una cuantizacion de 3 bits en formato MLX del modelo Agent-Venus-35BA3B, desarrollado por el Venus Team de Ant Group (inclusionAI) y publicado por NetProjects para Apple Silicon. El modelo original es un ajuste fino completo de Qwen/Qwen4-35B-A3B orientado a tareas de agente con herramientas, ficheros, navegadores y aplicaciones de escritorio, con capacidad de entrada de texto e imagen.

La arquitectura es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta build concreta aplica la receta LayerFit de cuantizacion por capas: los expertos enrutados se cuantizan a 3 bits, los caminos siempre activos (expertos compartidos e hiperconexiones) permanecen a 8 bits, la atencion y la atencion lineal usan entre 4 y 8 bits segun la capa, y la tabla n-gram de 12,8 GB se cuantiza a 4 bits con posibilidad de mapeo en memoria.

Su relevancia radica en que permite ejecutar en Mac con Apple Silicon un modelo de agente de 35B con vision, tool calling y modo de razonamiento configurable, manteniendo una fidelidad medida frente a los pesos BF16 originales del 81,5% de acuerdo top-1 en texto y codigo y del 92,5% en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y expertos compartidos; base Qwen4-35B-A3B |
| Parametros totales | 35B (según model card; recuento del repo sin verificar) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (expertos enrutados), 4-8 bits en atencion y atencion lineal, 8 bits en expertos compartidos e hiperconexiones, 4 bits en tabla n-gram |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 30,9 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Revision base | inclusionAI/Agent-Venus-35BA3B, revision b462b7c093d38d35e2fb877cf90a160667fc4a34 |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B es un ajuste fino completo de Qwen/Qwen4-35B-A3B realizado por el Venus Team de Ant Group. Se trata de un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, que incorpora atencion lineal, expertos compartidos e hiperconexiones, ademas de una cabeza MTP (multi-token prediction) que se conserva en esta build. El modelo acepta texto e imagenes como entrada y esta especializado en uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio.

La cuantizacion la realiza NetProjects con la receta LayerFit, que asigna precision por capa: los expertos enrutados quedan a 3 bits, los caminos siempre activos (expertos compartidos e hiperconexiones) a 8 bits, la atencion y la atencion lineal entre 4 y 8 bits segun la capa, y la tabla n-gram de 12,8 GB a 4 bits con mapeo en memoria. El redondeo emplea una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B, no sobre el modelo base Qwen4. La build se genero el 27 de diciembre de 2026 a partir de los pesos originales.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh; el valor por defecto del modelo es xhigh).
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Tool calling y function calling, con soporte de resultados de herramientas en conversaciones multi-turno.
- Uso de ordenador (computer use): el modelo esta entrenado para operar con las 19 herramientas de escritorio de Agent-Venus y su skill CUA.
- Razonamiento multi-paso y flujos de agente con ficheros, navegadores y aplicaciones de escritorio.
- Capacidad de matematicas: 46 de 50 respuestas correctas en GSM8K con razonamiento desactivado y muestreo voraz.
- Capacidades multilingues limitadas a ingles y chino.
- Cabeza MTP incluida para decodificacion especulativa.
- Etiquetas think para el modo de razonamiento, con control mediante reasoning_effort en los kwargs de la plantilla de chat.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo puede ejecutar tareas sobre aplicaciones nativas mediante las 19 herramientas de escritorio de Agent-Venus, aprovechando que la build MLX esta pensada para Apple Silicon y que el modelo base obtiene 83,1 en OSWorld-Verified.
- Agentes de navegador y manejo de ficheros: integrado en un pipeline de agente local que lea, edite y organice documentos, con tool calling nativo y contexto de conversacion multi-turno.
- Asistente de desarrollo en Mac: generacion y revision de codigo con llamadas a herramientas (ejecucion de tests, lectura de repositorio) desde un IDE o CLI local sin depender de la nube.
- Atencion al cliente automatizada con vision: el modelo puede procesar capturas de pantalla o imagenes adjuntas por el usuario y responder en ingles o chino, con tool calling para consultar sistemas internos.
- Analisis de documentos e imagenes en local: extraccion de informacion de capturas, diagramas o interfaces para flujos de back office, aprovechando la entrada image-text-to-text y la cuantizacion de 3 bits que reduce el peso a 30,9 GB.
- Automatizacion de tareas de terminal: el modelo base obtiene 86,7 en Terminal-Bench 2.1, por lo que es adecuado para agentes que ejecuten comandos y validen resultados de forma iterativa.
- Prototipado de agentes MCP: con 85,7 en MCP-Atlas, sirve para construir y evaluar servidores y clientes MCP en local antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados publicados por el Venus Team para el modelo original (no para esta build cuantizada):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual, media de 10 benchmarks | 81,6 | 77,7 |

Fidelidad de esta build frente a los pesos BF16 originales, con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 81,5% | 0,184 |
| Respuestas de chat (12 prompts) | 451 | 92,5% | 0,173 |

Matematicas: 46 de 50 respuestas correctas en las mismas 50 preguntas de GSM8K que los ficheros GGUF de NetProjects, con razonamiento desactivado y muestreo voraz.

## Requisitos de hardware

- Tamano de descarga: 30,9 GB en disco; la tabla n-gram de 12,8 GB es cuantizable a 4 bits y admite mapeo en memoria.
- VRAM/unified memory estimada: no disponible de forma explicita; el modelo esta disenado para Apple Silicon con memoria unificada y la build incluye opciones de offload a SSD (qwen4_ple_ssd_offload) y de expertos MoE (moe_expert_offload_enabled) para Macs con menos memoria.
- GPU recomendadas: Apple Silicon (M-series) con oMLX 0.8.7 o superior; no se indican GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente, gracias a las opciones de offload; no se especifica el minimo exacto.
- Opciones de despliegue: oMLX (instalacion de Homebrew, runtime Qwen4) o el runner offline incluido run_qwen4.py; existe tambien una build GGUF para llama.cpp.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B LayerFit MLX 3-bit (esta build) | 35B totales / 3B activos | no disponible | 81,5% acuerdo top-1 con BF16 en texto y codigo | Apache 2.0 | Hugging Face, MLX |
| Agent-Venus-35BA3B original (BF16) | 35B totales / 3B activos | no disponible | OSWorld-Verified 83,1; Terminal-Bench 2.1 86,7 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | OSWorld-Verified 61,2; Terminal-Bench 2.1 85,4 | no disponible | Hugging Face |
| Agent-Venus-35BA3B LayerFit MLX 4-bit | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |

Otras builds de la misma familia publicadas por NetProjects: MLX 2.5-bit, 4-bit, 5-bit, 6-bit y 8-bit, ademas de GGUF para llama.cpp.

## Limitaciones y advertencias

- Los benchmarks de capacidades (OSWorld, SkillsBench, MCP-Atlas, Terminal-Bench) corresponden al modelo original en BF16, no a esta build de 3 bits.
- La cuantizacion a 3 bits introduce deriva medible: 81,5% de acuerdo top-1 en texto y codigo frente al BF16, con KL media de 0,184.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- La longitud de contexto no esta publicada en la informacion disponible.
- El modelo esta especializado en agentes; el propio autor advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo y recomienda usar las 19 herramientas de escritorio de Agent-Venus y su skill CUA.
- Riesgo de alucinacion en tareas de agente y tool calling: no se han publicado tasas especificas de alucinacion para esta build.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo de Qwen; LayerFit es marca registrada de NetProjects.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Requiere el runtime Qwen4 de oMLX (probado con 0.8.7) y versiones concretas de transformers, xgrammar y torch; otras versiones pueden no funcionar.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Herramientas de escritorio (OSWorld-Verified): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Build MLX 4-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit
- Build MLX 2.5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4-35B-A3B LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- NetProjects: https://netprojects.com
