# yuriyurisa/DeepSeek-V4-Pro-0813

## Resumen

DeepSeek-V4-Pro-0813 es la versión definitiva del modelo insignia de la familia DeepSeek-V4, publicada por DeepSeek AI como sustituta de la versión preview. Se trata de un modelo de lenguaje de escala masiva (1,65 billones de parámetros totales según los pesos en safetensors) orientado a tareas agénticas, generación de código en producción y razonamiento complejo. Su principal novedad frente a la preview es la incorporación del módulo de decodificación especulativa DSpark y una mejora sustancial en capacidades de agente, con incrementos notables en benchmarks como DeepSWE (de 12,8 a 62,7) o NL2Repo (de 38,5 a 61,5).

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial, y emplea el formato de pesos safetensors con cuantización fp8 de 8 bits. El repositorio ocupa 892,8 GB, lo que refleja la magnitud de los pesos. La model card indica que es competitivo con los modelos propietarios más potentes del momento (Opus-4.8, Fable-5, Kimi K3, GLM-5.2) en pruebas de agentes, terminal y desarrollo de software.

La relevancia actual del modelo radica en su enfoque explícito hacia entornos de producción agénticos: incorpora un parámetro `reasoning_effort` con tres niveles (low, high, max), un template de codificación propio en Python en lugar de Jinja, y soporte nativo para vLLM y SGLang con decodificación especulativa DSpark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el tag `deepseek_v4` y el uso de `--enable-expert-parallel` en vLLM |
| Parámetros totales | 1.650.497.936.906 (1,65 billones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp8 (8-bit); kv-cache en fp8; indexer cache en fp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un transformer con mezcla de expertos (MoE), dado el tag `deepseek_v4`, el backend `deep_gemm_mega_moe` empleado en vLLM y el flag `--enable-expert-parallel`. La model card menciona que se construye sobre la estructura del modelo DeepSeek-V4-Pro (Preview) y que añade un módulo de decodificación especulativa DSpark. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica más destacada es DSpark, un mecanismo de decodificación especulativa que se activa en vLLM con `--speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"greedy"}'` y en SGLang con `--speculative-algorithm DSPARK`. El modelo también incorpora un modo de razonamiento configurable mediante `reasoning_effort` (low, high, max) y un sistema de codificación de mensajes propio en Python (carpeta `encoding`) en lugar de un chat template Jinja estándar.

## Capacidades

- Generación de texto y razonamiento complejo con modo de deliberación configurable en tres niveles (low, high, max).
- Capacidades agénticas avanzadas: ejecución multi-paso, uso de herramientas y resolución de tareas de terminal (Terminal Bench 2.1: 87,9).
- Generación y modificación de código en entornos de producción, incluyendo tareas de desarrollo full-stack (DSBench-FullStack: 71,1).
- Razonamiento con y sin herramientas (HLE: 42,7 sin herramientas / 60,0 con herramientas).
- Capacidades de ciberseguridad ofensiva/defensiva evaluadas en Cybergym (83,3).
- Tool calling y function calling en formato compatible con OpenAI, mediante los scripts de codificación proporcionados.
- Soporte de agentes autónomos en frameworks como DeepSeek Harness.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de codificación autónomos: el modelo puede integrarse en pipelines de CI/CD para resolver issues, generar parches y ejecutar tareas de terminal, con resultados de 87,9 en Terminal Bench 2.1 y 62,7 en DeepSWE.
- Desarrollo full-stack asistido: generación de aplicaciones completas a partir de especificaciones en lenguaje natural, respaldado por 71,1 en DSBench-FullStack.
- Automatización de operaciones de terminal y sistemas: ejecución de comandos, diagnóstico y resolución de incidencias en entornos de línea de comandos.
- Análisis de seguridad y ciberseguridad: tareas de detección y respuesta evaluadas en Cybergym (83,3), útil en equipos de seguridad defensiva.
- Razonamiento profundo con herramientas: investigación y resolución de problemas complejos que requieren consulta a APIs externas, con 60,0 en HLE con herramientas.
- Automatización de flujos de trabajo empresariales: orquestación de tareas multi-paso con tool calling, respaldado por 74,1 en Toolathlon-Verified.
- Asistentes de razonamiento de alta exigencia: uso del nivel `reasoning_effort: max` para problemas matemáticos, científicos o de planificación que requieren deliberación extensa.

## Benchmarks y rendimiento

| Benchmark | DeepSeek-V4-Pro-0813 | DeepSeek-V4-Flash-0731 | DeepSeek-V4-Pro (Preview) | GLM-5.2 | Kimi K3 | Opus-4.8 | Fable-5 (w/ fallback) |
|---|---|---|---|---|---|---|---|
| HLE (wo / w tools) | 42,7 / 60,0 | 37,8 / 51,5 | 37,7 / 48,2 | 40,5 / 54,7 | 43,5 / 56,0 | 49,8 / 57,9 | 53,3 / 63,0 |
| Terminal Bench 2.1 | 87,9 | 82,7 | 72,1 | 81,0 | 88,3 | 85,0 | 88,0 |
| NL2Repo | 61,5 | 54,2 | 38,5 | 48,9 | - | 69,7 | - |
| Cybergym | 83,3 | 76,7 | 52,7 | - | 80,0 | 78,3 | 83,1 |
| DeepSWE | 62,7 | 54,4 | 12,8 | 46,2 | 67,5 | 58,0 | 70,0 |
| Toolathlon-Verified | 74,1 | 70,3 | 55,9 | 59,9 | 76,5 | 76,2 | 77,9 |
| Agents' Last Exam | 25,7 | 25,2 | 16,5 | 23,8 | 27,6 | 25,7 | - |
| AutomationBench (Public) | 31,8 | 25,1 | 12,8 | 12,9 | 30,8 | 27,2 | 29,1 |
| DSBench-FullStack † | 71,1 | 68,7 | 41,8 | 61,8 | 73,7 | 71,6 | 77,2 |
| DSBench-Hard † | 67,2 | 59,6 | 31,1 | 54,5 | 63,0 | 71,7 | 68,3 |

Notas: las tareas de agente de código se evaluaron con el modo mínimo de DeepSeek Harness, `max` reasoning effort, `temperature = 1.0` y `top_p = 0.95`. DSBench-FullStack y DSBench-Hard son conjuntos internos.

## Requisitos de hardware

- VRAM estimada: con 1,65 billones de parámetros en fp8, los pesos ocupan aproximadamente 1,65 TB; el despliegue requiere múltiples nodos con GPUs de gran memoria.
- GPU recomendadas: la model card muestra un despliegue de referencia en un nodo con 4×GB300 mediante vLLM con data-parallel-size 4 y expert-parallel.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en configuraciones de una sola GPU.
- Opciones de despliegue: vLLM (con backend `deep_gemm_mega_moe`, kv-cache fp8, block-size 256, DSpark) y SGLang (con `--speculative-algorithm DSPARK`). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; DSpark está diseñado para acelerar la decodificación con 7 tokens especulativos por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | DeepSWE | Terminal Bench 2.1 | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro-0813 | 1,65 B (total) | no disponible | MIT | 62,7 | 87,9 | Pesos abiertos en HF |
| Kimi K3 | no disponible | no disponible | no disponible | 67,5 | 88,3 | no disponible |
| Opus-4.8 | no disponible | no disponible | propietaria | 58,0 | 85,0 | API propietaria |
| GLM-5.2 | no disponible | no disponible | no disponible | 46,2 | 81,0 | no disponible |
| DeepSeek-V4-Flash-0731 | no disponible | no disponible | no disponible | 54,4 | 82,7 | Pesos abiertos en HF |

DeepSeek-V4-Pro-0813 destaca por ofrecer pesos abiertos bajo MIT con rendimiento cercano a modelos propietarios de primer nivel, superando a Opus-4.8 en DeepSWE y Terminal Bench, y quedando por debajo de Kimi K3 y Fable-5 en algunas pruebas.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no cuantificado en la información disponible.
- No se especifican los idiomas soportados ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento (no detalladas).
- El modelo no incluye chat template Jinja; requiere usar los scripts de la carpeta `encoding`, lo que añade complejidad de integración.
- El despliegue exige infraestructura multi-GPU de gama alta (nodos GB300), lo que limita su uso a organizaciones con recursos considerables.
- Los benchmarks DSBench-FullStack y DSBench-Hard son conjuntos internos del autor, no verificables de forma independiente.
- El repositorio tiene 0 likes y 222 descargas en el momento de la ficha; la autoría del espacio (`yuriyurisa`) no coincide con la organización oficial `deepseek-ai`, lo que exige precaución sobre la procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/yuriyurisa/DeepSeek-V4-Pro-0813
- Informe técnico (arXiv): https://arxiv.org/abs/2606.19348
- Página oficial DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter/X de DeepSeek: https://twitter.com/deepseek_ai
- Receta de vLLM: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro
