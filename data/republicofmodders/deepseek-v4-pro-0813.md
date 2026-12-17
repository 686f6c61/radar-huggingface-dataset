# RepublicOfModders/DeepSeek-V4-Pro-0813

## Resumen

DeepSeek-V4-Pro-0813 es la versión estable de DeepSeek-V4-Pro, publicada en el repositorio de Hugging Face `RepublicOfModders/DeepSeek-V4-Pro-0813` y atribuida en la model card a DeepSeek AI. Sustituye a la versión preview e incorpora un módulo de decodificación especulativa denominado DSpark, orientado a mejorar el rendimiento en entornos de producción y, en particular, las capacidades agénticas. Según la model card, supera a la preview en todos los benchmarks listados y se declara competitivo con modelos propietarios de primer nivel.

El modelo se distribuye en formato `safetensors` con pesos en 8 bits y fp8, y la configuración de despliegue de vLLM incluida en la model card hace referencia a paralelismo de expertos (`--enable-expert-parallel`), lo que indica una arquitectura de mezcla de expertos (MoE). El repositorio ocupa 892,8 GB, un tamaño coherente con un modelo MoE de gran escala, aunque el número exacto de parámetros no está verificado en la información disponible.

Su relevancia inmediata radica en el enfoque en tareas agénticas de código y automatización: los benchmarks reportados (Terminal Bench 2.1, DeepSWE, Toolathlon-Verified, AutomationBench) apuntan a un uso intensivo en agentes que ejecutan herramientas y editan repositorios, más que a generación de texto genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la configuración de vLLM (`--enable-expert-parallel`, `--moe-backend deep_gemm_mega_moe`); tipo `deepseek_v4` en los tags |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; el tamaño del repo es de 892,8 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit y fp8 (según tags y configuración de despliegue: `--kv-cache-dtype fp8`, `use_fp4_indexer_cache`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La model card describe el modelo como construido sobre la estructura de DeepSeek-V4-Pro (Preview), a la que se añade un módulo de decodificación especulativa DSpark. La configuración de servicio con vLLM confirma el uso de paralelismo de expertos y de un backend MoE específico (`deep_gemm_mega_moe`), además de una caché de índice en fp4 (`use_fp4_indexer_cache`), un detalle propio de mecanismos de atención con indexación dispersa. El tamaño del repositorio, 892,8 GB en safetensors con pesos en 8 bits y fp8, es consistente con un modelo MoE de gran escala, pero no se publican en la información disponible el número de parámetros totales ni los activos por token.

No se detallan en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacada es DSpark: se activa en vLLM con `--speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"greedy"}'` y en SGLang con `--speculative-algorithm DSPARK`, lo que sugiere una decodificación especulativa con 7 tokens de borrador y muestreo voraz. También se introduce un parámetro `reasoning_effort` con tres niveles (`low`, `high`, `max`) que controla la cantidad de deliberación antes de responder, y se sustituye la plantilla Jinja por una carpeta `encoding` con scripts Python para codificar mensajes en formato compatible con OpenAI y parsear la salida.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` en tres niveles (`low`, `high`, `max`).
- Razonamiento con y sin herramientas: el benchmark HLE se reporta en ambas modalidades (42,7 sin herramientas y 60,0 con herramientas).
- Uso de herramientas y function calling: evaluado en Toolathlon-Verified (74,1) y AutomationBench (31,8).
- Capacidades agénticas de múltiples pasos: Terminal Bench 2.1 (87,9), Agents' Last Exam (25,7), Cybergym (83,3).
- Ingeniería de software y edición de repositorios: NL2Repo (61,5), DeepSWE (62,7) y los conjuntos internos DSBench-FullStack (71,1) y DSBench-Hard (67,2).
- Codificación de mensajes compatible con OpenAI mediante la carpeta `encoding`, sin plantilla Jinja incluida.
- Decodificación especulativa DSpark para reducir latencia en inferencia.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de programación autónomos sobre repositorios: el modelo puede encadenar lectura de ficheros, edición y ejecución de comandos en un bucle multi-paso, respaldado por los resultados de Terminal Bench 2.1 (87,9) y DeepSWE (62,7), que miden exactamente ese tipo de tarea.
- Generación de código a partir de especificaciones en lenguaje natural: con NL2Repo en 61,5, es adecuado para pipelines que convierten requisitos en estructuras de proyecto completas, integrándose en herramientas de andamiaje de repositorios.
- Automatización de flujos con herramientas externas: Toolathlon-Verified (74,1) y AutomationBench (31,8) indican que puede orquestar llamadas a APIs y acciones sobre sistemas de terceros en tareas de automatización de oficina o back-office.
- Revisión y análisis de seguridad de código: Cybergym (83,3) sugiere uso en tareas de detección y explotación controlada de vulnerabilidades dentro de entornos aislados de evaluación.
- Asistentes de razonamiento con acceso a herramientas: el salto de HLE de 42,7 a 60,0 al habilitar herramientas lo hace apto para asistentes que combinan deliberación interna con búsqueda o cálculo externo.
- Atención técnica especializada con razonamiento profundo: el nivel `reasoning_effort="max"` permite dedicar más cómputo a problemas difíciles antes de responder, útil en diagnóstico de incidencias o análisis de causa raíz.
- Servicio de inferencia de alto rendimiento: con DSpark y despliegue en vLLM o SGLang sobre nodos multi-GPU, puede servir cargas concurrentes de agentes donde la latencia por token es crítica.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con DeepSeek Harness en modo mínimo, `max` reasoning effort, `temperature = 1.0`, `top_p = 0.95`):

| Benchmark | DeepSeek-V4-Pro-0813 | DeepSeek-V4-Flash-0731 | DeepSeek-V4-Pro (Preview) | GLM-5.2 | Kimi K3 | Opus-4.8 | Fable-5 (w/ fallback) |
|---|---|---|---|---|---|---|---|
| HLE (sin / con herramientas) | 42,7 / 60,0 | 37,8 / 51,5 | 37,7 / 48,2 | 40,5 / 54,7 | 43,5 / 56,0 | 49,8 / 57,9 | 53,3 / 63,0 |
| Terminal Bench 2.1 | 87,9 | 82,7 | 72,1 | 81,0 | 88,3 | 85,0 | 88,0 |
| NL2Repo | 61,5 | 54,2 | 38,5 | 48,9 | - | 69,7 | - |
| Cybergym | 83,3 | 76,7 | 52,7 | - | 80,0 | 78,3 | 83,1 |
| DeepSWE | 62,7 | 54,4 | 12,8 | 46,2 | 67,5 | 58,0 | 70,0 |
| Toolathlon-Verified | 74,1 | 70,3 | 55,9 | 59,9 | 76,5 | 76,2 | 77,9 |
| Agents' Last Exam | 25,7 | 25,2 | 16,5 | 23,8 | 27,6 | 25,7 | - |
| AutomationBench (Public) | 31,8 | 25,1 | 12,8 | 12,9 | 30,8 | 27,2 | 29,1 |
| DSBench-FullStack (interno) | 71,1 | 68,7 | 41,8 | 61,8 | 73,7 | 71,6 | 77,2 |
| DSBench-Hard (interno) | 67,2 | 59,6 | 31,1 | 54,5 | 63,0 | 71,7 | 68,3 |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 892,8 GB en safetensors con pesos en 8 bits y fp8, por lo que la inferencia requiere un entorno multi-GPU de centro de datos; no cabe en GPU de consumo.
- Configuración de referencia de la model card: un nodo de 4 GPU GB300 con vLLM (`--data-parallel-size 4 --enable-expert-parallel`).
- GPU recomendadas: GB300 (configuración validada por el autor), H100 y A100 de 80 GB en configuraciones multi-GPU; no hay datos publicados para otras.
- GPU de consumo: no viable por tamaño de pesos y caché KV.
- Opciones de despliegue: vLLM (con `--speculative-config` para DSpark, `--kv-cache-dtype fp8`, `--block-size 256`, `--moe-backend deep_gemm_mega_moe`) y SGLang (`--speculative-algorithm DSPARK`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor recomienda DSpark con 7 tokens especulativos y muestreo voraz para reducir latencia, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Licencia | Contexto | Puntos fuertes según la tabla | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-0813 | MIT | No disponible | Terminal Bench 2.1 (87,9), Cybergym (83,3), DeepSWE (62,7), AutomationBench (31,8) | Pesos abiertos en Hugging Face |
| DeepSeek-V4-Flash-0731 | No disponible | No disponible | Versión ligera de la misma familia; rinde por debajo en todos los benchmarks listados | Pesos en Hugging Face (no verificado) |
| Kimi K3 | No disponible | No disponible | Lidera en Agents' Last Exam (27,6), Toolathlon-Verified (76,5), Terminal Bench 2.1 (88,3) y DSBench-FullStack (73,7) | No disponible |
| Opus-4.8 | Propietaria | No disponible | Mejor en HLE sin herramientas (49,8) y NL2Repo (69,7); inferior en Terminal Bench 2.1 y Cybergym | Solo API |
| Fable-5 (w/ fallback) | Propietaria | No disponible | Mejor en HLE (53,3 / 63,0), DeepSWE (70,0) y DSBench-FullStack (77,2) | Solo API |

La ventaja diferencial de DeepSeek-V4-Pro-0813 frente a los modelos propietarios de la comparativa es la licencia MIT con pesos abiertos, manteniendo resultados cercanos en tareas agénticas de terminal y ciberseguridad, aunque por detrás en HLE y en los conjuntos internos de desarrollo full-stack.

## Limitaciones y advertencias

- El recuento de parámetros del Hub no está verificado y la model card no publica parámetros totales, activos ni longitud de contexto; cualquier planificación de capacidad debe hacerse con mediciones propias.
- El repositorio pesa 892,8 GB, lo que descarta el despliegue en hardware de consumo y exige infraestructura multi-GPU de centro de datos.
- No se incluye plantilla Jinja de chat: es obligatorio usar la carpeta `encoding` y sus scripts para codificar mensajes y parsear la salida; un uso incorrecto del formato degrada la calidad de forma no evidente.
- El autor no documenta sesgos conocidos, riesgos de alucinación ni cobertura de idiomas; deben evaluarse antes de producción.
- Los resultados de DSBench-FullStack y DSBench-Hard provienen de conjuntos internos del autor, no verificables de forma independiente.
- Los benchmarks se obtuvieron con un framework y unos parámetros concretos (DeepSeek Harness en modo mínimo, `reasoning_effort="max"`, `temperature = 1.0`, `top_p = 0.95`); otros ajustes pueden dar resultados distintos.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero el modelo no incluye garantías ni cláusulas de uso aceptable en la información disponible.
- El repositorio pertenece a la cuenta `RepublicOfModders`, no a la cuenta oficial `deepseek-ai`; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Pro-0813
- Informe técnico (arXiv): https://arxiv.org/abs/2606.19348
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Cuenta oficial de DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Receta de vLLM: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
- Carpeta de codificación (referenciada en la model card): `encoding/README.md` dentro del repositorio
