# RepublicOfModders/DeepSeek-V4-Flash-0731

## Resumen

DeepSeek-V4-Flash-0731 es la versión oficial de DeepSeek-V4-Flash, que sustituye a la versión preview e incorpora mejoras sustanciales en capacidades agénticas. El modelo se distribuye como un repositorio de 166,9 GB en formato safetensors con pesos en 8 bits y FP8, orientado a generación de texto y compatible con endpoints de la API de OpenAI. La model card lo presenta como un modelo de arquitectura tipo Mixture-of-Experts (MoE) con decodificación especulativa integrada mediante el módulo DSpark.

La relevancia de esta versión radica en su rendimiento en tareas de agentes y desarrollo de software: según la model card, supera a DeepSeek-V4-Pro (Preview) en todos los benchmarks publicados pese a tener un número de parámetros activados mucho menor, y se sitúa cerca de modelos propietarios como Opus-4.8 en pruebas como Terminal Bench 2.1 (82,7 frente a 85,0) o Agents' Last Exam (25,2 frente a 25,7). La licencia MIT facilita su uso comercial.

El repositorio está publicado bajo la cuenta RepublicOfModders, con cero descargas y cero likes en el momento de la consulta, y no incluye plantilla de chat en formato Jinja: en su lugar se proporciona una carpeta `encoding` con scripts Python para codificar y decodificar mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con módulo de decodificación especulativa DSpark; tag `deepseek_v4` |
| Parametros totales | no disponible (el recuento del repositorio no está verificado y no se debe inferir de él) |
| Parametros activos | no disponible (la model card indica que es "far smaller" que DeepSeek-V4-Pro, sin cifra concreta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit y FP8 (según tags del repositorio); la receta de vLLM usa KV cache en FP8 y FP4 para el indexer cache |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card describe DeepSeek-V4-Flash-0731 como un modelo con la misma estructura que DeepSeek-V4-Flash-DSpark, es decir, con un módulo de decodificación especulativa acoplado al modelo objetivo. La inferencia se acelera con DSpark, que en vLLM se activa mediante `--speculative-config` con método `dspark`, 7 tokens especulativos y muestreo greedy del draft; en SGLang se activa con `--speculative-algorithm DSPARK`, sin ruta de draft model separada porque los pesos de draft y objetivo provienen del mismo checkpoint.

El modelo expone un parámetro `reasoning_effort` con tres niveles (`low`, `high`, `max`) que controla cuánto delibera antes de responder, y un modo de pensamiento (`thinking_mode`) que produce contenido de razonamiento separado del texto final. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se dispone de la longitud de contexto ni del número exacto de parámetros totales o activos.

## Capacidades

- Generación de texto con modo de razonamiento explícito y tres niveles de esfuerzo (`low`, `high`, `max`).
- Capacidades agénticas reforzadas: la model card destaca mejoras sustanciales frente a la preview en tareas de agentes de código y uso de herramientas.
- Uso de herramientas y function calling, evidenciado por los benchmarks Toolathlon-Verified y AutomationBench Public.
- Resolución de tareas de terminal y desarrollo de software (Terminal Bench 2.1, NL2Repo, DeepSWE, DSBench-FullStack y DSBench-Hard).
- Ciberseguridad ofensiva/defensiva evaluada en Cybergym.
- Razonamiento multi-paso en entornos de agente (Agents' Last Exam).
- Codificación de mensajes en formato compatible con OpenAI mediante la carpeta `encoding` (sin plantilla Jinja).
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Agentes de desarrollo de software autónomos: el modelo puede operar sobre repositorios y terminales, como muestran los resultados en Terminal Bench 2.1 (82,7) y NL2Repo (54,2), integrándose en flujos de trabajo donde el agente ejecuta comandos, edita ficheros y valida cambios.
- Automatización de tareas de full-stack: con 68,7 en DSBench-FullStack, es adecuado para pipelines que generan y modifican aplicaciones completas a partir de especificaciones, siempre que se despliegue con el framework de agente DeepSeek Harness en modo minimal.
- Asistentes de código en producción: el soporte de tool calling y el modo de razonamiento configurable permiten integrarlo en IDE o CI/CD con distintos niveles de esfuerzo según la criticidad de la tarea.
- Agentes de automatización de flujos empresariales: los resultados en Toolathlon-Verified (70,3) y AutomationBench Public (25,1) lo hacen apto para orquestar herramientas externas en procesos multi-paso.
- Evaluación y análisis de seguridad: el rendimiento en Cybergym (76,7) permite emplearlo en tareas de auditoría y análisis de vulnerabilidades, con las cautelas habituales de uso dual.
- Servicio de chat compatible con OpenAI: al exponer codificación de mensajes en formato OpenAI y desplegarse con vLLM o SGLang, puede sustituir endpoints existentes sin reescribir clientes.
- Razonamiento de alta exigencia: el nivel `max` de `reasoning_effort` con temperatura 1,0 y top_p 0,95 es la configuración usada en las evaluaciones publicadas, adecuada para problemas complejos donde la latencia es secundaria.

## Benchmarks y rendimiento

| Benchmark | DeepSeek-V4-Flash-0731 | DeepSeek-V4-Flash (Preview) | DeepSeek-V4-Pro (Preview) | GLM-5.2 | Opus-4.8 |
|---|---:|---:|---:|---:|---:|
| Terminal Bench 2.1 | 82,7 | 61,8 | 72,1 | 81,0 | 85,0 |
| NL2Repo | 54,2 | 39,4 | 38,5 | 48,9 | 69,7 |
| Cybergym | 76,7 | 38,7 | 52,7 | - | 83,1 |
| DeepSWE | 54,4 | 7,3 | 12,8 | 46,2 | 58,0 |
| Toolathlon-Verified | 70,3 | 49,7 | 55,9 | 59,9 | 76,2 |
| Agents' Last Exam | 25,2 | 15,8 | 16,5 | 23,8 | 25,7 |
| AutomationBench Public | 25,1 | 10,8 | 12,8 | 12,9 | 27,2 |
| DSBench-FullStack † | 68,7 | 37,0 | 41,8 | 61,8 | 71,6 |
| DSBench-Hard † | 59,6 | 25,8 | 31,1 | 54,5 | 71,7 |

Notas de la model card: las tareas de Code Agent se evaluaron con el modo minimal de DeepSeek Harness (pendiente de publicación) como framework de agente, con `max` reasoning effort y `temperature = 1.0, top_p = 0.95`. DSBench-FullStack y DSBench-Hard son conjuntos internos de desarrollo full-stack y de problemas difíciles de agentes de código, respectivamente. No se han publicado resultados en benchmarks clásicos como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 166,9 GB en pesos 8-bit/FP8, por lo que la inferencia requiere hardware de centro de datos; no se debe inferir el tamaño a partir del recuento de parámetros del repositorio.
- GPU recomendadas: la receta oficial de vLLM sirve el modelo en un nodo de 4×GB300 con `--data-parallel-size 4` y `--enable-expert-parallel`. La documentación de SGLang incluye configuraciones para GB300 con cuantización FP4.
- GPU de consumo: no hay evidencia de que quepa en GPU de consumo (RTX 4090 o similares) en la información proporcionada.
- Opciones de despliegue: vLLM (con `--trust-remote-code`, `--kv-cache-dtype fp8`, `--block-size 256`, backend `deep_gemm_mega_moe` y `--speculative-config` con método `dspark`) y SGLang (con `--speculative-algorithm DSPARK`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa DSpark con 7 tokens draft y muestreo greedy está orientada a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 | MoE con DSpark | no disponible | Terminal Bench 2.1: 82,7; DeepSWE: 54,4 | MIT | Hugging Face (repo RepublicOfModders) |
| DeepSeek-V4-Flash (Preview) | MoE | no disponible | Terminal Bench 2.1: 61,8; DeepSWE: 7,3 | no disponible | versión previa |
| DeepSeek-V4-Pro (Preview) | MoE de mayor tamaño activado | no disponible | Terminal Bench 2.1: 72,1; DeepSWE: 12,8 | no disponible | versión previa |
| GLM-5.2 | no disponible | no disponible | Terminal Bench 2.1: 81,0; DSBench-FullStack: 61,8 | no disponible | no disponible |
| Opus-4.8 | propietario | no disponible | Terminal Bench 2.1: 85,0; DSBench-Hard: 71,7 | propietario | API |

La comparativa se limita a los datos de la model card; no se dispone de parámetros, contexto ni licencias de los modelos de referencia.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; se recomienda evaluación propia antes de uso en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento y el nivel `max` de esfuerzo pueden mitigarlo parcialmente a costa de latencia.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar comportamiento en ventanas largas o en castellano.
- La licencia MIT permite uso comercial, pero el modelo se distribuye con `--trust-remote-code` en las recetas oficiales, lo que implica ejecutar código del repositorio.
- No incluye plantilla de chat Jinja: la integración requiere usar la carpeta `encoding` y sus scripts Python, lo que añade complejidad frente a modelos con plantilla estándar.
- Los resultados de benchmarks de Code Agent dependen del framework DeepSeek Harness en modo minimal, que no está publicado; la reproducibilidad externa está limitada.
- DSBench-FullStack y DSBench-Hard son conjuntos internos, no auditables de forma independiente.
- El repositorio analizado (RepublicOfModders) tiene cero descargas y cero likes y no coincide con la cuenta oficial deepseek-ai enlazada en la model card; conviene verificar la procedencia de los pesos antes de desplegarlos.
- El despliegue requiere hardware de centro de datos (nodo 4×GB300 según la receta oficial) y no hay indicios de viabilidad en GPU de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Flash-0731
- Informe técnico (arXiv): https://arxiv.org/abs/2606.19348
- Página oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Modelo relacionado DeepSeek-V4-Flash-DSpark: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-DSpark
- Receta de vLLM: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Flash?hardware=b300&features=tool_calling,reasoning
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4#hw=gb300&variant=flash-official&quant=fp4&strategy=low-latency&nodes=single
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
