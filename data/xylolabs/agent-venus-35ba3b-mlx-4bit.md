# Xylolabs/Agent-Venus-35BA3B-MLX-4bit

## Resumen

Agent-Venus-35BA3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo inclusiónAI/Agent-Venus-35BA3B, desarrollada por Xylolabs para su uso con mlx-lm y oMLX en Apple Silicon. El modelo base, creado por el equipo Venus de Ant Group, es un mixture-of-experts (MoE) multimodal de 35 B de parámetros totales y 3 B activos, especializado en tareas de agente: uso de herramientas, manipulación de ficheros, navegadores y aplicaciones de escritorio.

Esta versión cuantizada ocupa 35,73 GB e incluye además un drafter MTP (multi-token prediction) de 913 MB que permite decodificación especulativa. El repositorio se publicó el 28 de diciembre de 2026 y acumula 207 descargas y 12 likes. Es relevante porque permite ejecutar en Mac un modelo MoE pensado para agentes con tool calling, manteniendo un 89,2 % de acuerdo top-1 con BF16 según las métricas del autor de la cuantización.

La ficha se centra en la variante MLX-4bit; los datos no disponibles de la model card se indican explícitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tag `qwen4_moe`), transformer multimodal |
| Parametros totales | 35 B (denominación 35BA3B) |
| Parametros activos | 3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (existen variantes 3, 6 y 8-bit del mismo autor) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye `model-mtp.safetensors` (913 MB) |

## Arquitectura y entrenamiento

La model card disponible no detalla la arquitectura interna del modelo base (capas, atención, datos de entrenamiento, RLHF/DPO, composición del dataset). Se conoce únicamente que es un mixture-of-experts de 35 B totales con 3 B activos, etiquetado como multimodal y orientado a agentes, y que la familia Agent-Venus está entrenada para completar tareas respetando el alcance de la petición del usuario (énfasis en la frontera capacidad-seguridad, según el lema del proyecto «Advancing the Capability–Safety Frontier in Efficient Agentic Intelligence»). Existe un informe técnico en arXiv:2612.39625 que puede contener los detalles de entrenamiento, pero no se incluye en la información proporcionada.

Esta variante MLX-4bit es una cuantización post-entrenamiento (formato `mlx-lm`), que requiere el PR 2140 de mlx-lm para cargar esta arquitectura. Incluye un drafter MTP que oMLX 0.8.6rc1 o superior puede usar con `mtp_enabled = true`. El changelog del 29-12-2026 indica un ajuste con preguntas cortas que subió 7,1 puntos el acuerdo del primer token con BF16 y redujo la KL en 0,197 sobre 240 preguntas.

## Capacidades

- Generación de texto en inglés y chino.
- Uso de herramientas y function calling (tag `tool-use`, medición de fidelidad en tareas de tool use).
- Comportamiento de agente multi-paso: trabajo con herramientas, ficheros, navegadores y aplicaciones de escritorio (CUA, computer-use).
- Capacidades multimodales en el modelo base (la variante MLX-4bit es solo texto).
- Decodificación especulativa con el drafter MTP incluido.
- No se dispone de información sobre modo de razonamiento explícito, visión, audio ni otros modos especializados en la documentación disponible.

## Casos de uso

- **Agentes de escritorio (CUA) en macOS**: el modelo y el drafter MTP se integran con oMLX y el CUA Skill oficial, lo que permite pilotar clics, ventanas y menús desde una Mac con Apple Silicon, sin GPU dedicada.
- **Asistentes de código con tool calling**: mediante mlx-lm, el modelo puede generar código y encadenar llamadas a funciones en pipelines locales; el doc sugiere directamente usarlo dentro de agentes de programación con un prompt de arranque.
- **Automatización de tareas de ficheros en local**: 3 B activos hacen viable la inferencia interactiva en un portátil Apple con 48–64 GB de memoria unificada para tareas de lectura, escritura y transformación de ficheros.
- **Experimentos de investigación en agentes**: la cuantización 4-bit reduce el coste de iteración para evaluar comportamiento de herramienta (tool use) o comparar frente a BF16 con las métricas KL y top-1 publicadas.
- **Evaluación de compromiso capacidad-seguridad**: el modelo base se entrenó explícitamente en esa frontera; usuarios que investiguen adherencia al alcance de la petición del usuario lo tienen como caso de referencia.
- **Despliegue en contextos con restricciones de red**: el formato safetensors/MLX permite ejecución local completa sin servicios en la nube, relevante para datos sensibles.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). KL menor es mejor; Top-1 mayor es mejor.

| Cuantización | Tamano | Chat KL | Tool use KL | Code KL | Long texts KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 59,93 GB | 0,0816 | 0,3473 | 0,0103 | 0,0236 | 0,0894 | 91,8 % |
| Xylolabs MLX 6-bit | 46,75 GB | 0,0937 | 0,3588 | 0,0133 | 0,0300 | 0,0984 | 91,0 % |
| Xylolabs MLX 4-bit | 35,73 GB | 0,1309 | 0,4137 | 0,0270 | 0,0586 | 0,1331 | 89,2 % |
| Xylolabs MLX 3-bit | 28,67 GB | 0,2150 | 0,5372 | 0,0679 | 0,1384 | 0,2249 | 85,5 % |

No hay resultados de benchmarks de tarea (MMLU, GSM8K, HumanEval, etc.) en la información disponible; el repo del modelo base enlaza a un `benchmarks/README.md` del proyecto Agent-Venus con resultados completos que no se reproducen aquí.

## Requisitos de hardware

- **Inferencia con pesos 4-bit**: ~36 GB de pesos + memoria para el KV cache y el drafter MTP (913 MB). La model card no especifica VRAM; se indica únicamente el tamaño del repositorio.
- **Plataforma objetivo**: Apple Silicon (mlx y oMLX), no CUDA. No se indican GPU NVIDIA recomendadas.
- **Cabe en consumer**: sí, en Mac con memoria unificada de 48 GB o superior (64 GB recomendado para margen). No cabe en Mac de 16/24/32 GB.
- **Despliegue**: mlx-lm (requiere el PR 2140 del repositorio mlx-lm) u oMLX 0.8.6rc1+. vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato MLX según la información disponible; para esas pilas habría que buscar las cuantizaciones GGUF correspondientes del modelo base, si existen.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Tamaño | Licencia | Plataforma |
|---|---:|---:|---:|---|---|
| Agent-Venus-35BA3B-MLX-4bit (esta ficha) | 35 B / 3 B | no disponible | 35,73 GB | Apache 2.0 | Apple Silicon (mlx) |
| Agent-Venus-35BA3B-MLX-8bit | 35 B / 3 B | no disponible | 59,93 GB | Apache 2.0 | Apple Silicon (mlx) |
| Agent-Venus-125BA6B | 125 B / 6 B | no disponible | no disponible | Apache 2.0 | no disponible |
| Agent-Venus-35BA3B (BF16 base) | 35 B / 3 B | no disponible | no disponible | Apache 2.0 | multi-plataforma |

No se dispone de información sobre modelos de terceros comparables ni sobre el rendimiento de tareas de este modelo frente a ellos.

## Limitaciones y advertencias

- **Idiomas**: solo inglés y chino; el rendimiento en castellano no está garantizado.
- **Multimodalidad**: la ficha correspondiente a la variante MLX-4bit es explícitamente text-only; no opera visión ni audio.
- **Riesgo de alucinación y sesgos**: no se documentan evaluaciones de sesgo o alucinación en la información disponible.
- **Fidelidad limitada**: la Top-1 frente a BF16 del 89,2 % y las KL de tool use (0,4137) y chat (0,1309) son peores que en las versiones 6-bit y 8-bit; para tareas de agente críticas conviene evaluar frente a la versión 6-bit/8-bit o BF16.
- **Complejidad de despliegue**: mlx-lm requiere instalar el PR 2140 (rama de desarrollo), no una versión estable; el uso del drafter MTP exige oMLX 0.8.6rc1 o superior.
- **Changelog activo**: el ajuste del 29-12-2026 muestra que la cuantización se retocó recientemente; los pesos actuales pueden diferir de los que se usaron en evaluaciones previas.
- **Licencia**: Apache 2.0; uso comercial permitido con las obligaciones de atribución y NOTICE del proyecto.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Familia Agent-Venus (repo 125BA6B): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Informe técnico (arXiv): https://arxiv.org/pdf/2612.39625
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm (PR 2140 para esta arquitectura)
- Cuantizaciones 8-bit, 6-bit y 3-bit del mismo autor: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-8bit , https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-6bit , https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-3bit
- CUA Skill y demo macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Los resultados de búsqueda web recuperados (CRAT, etc.) no son relevantes para este modelo y no se incluyen.
