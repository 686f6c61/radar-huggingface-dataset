# rdsm/qwen4-35b-gguf-terminal-hermes

## Resumen

Qwen4-35B-A3B Terminal Hermes v2 es una edición GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, afinada por el usuario independiente rdsm mediante un proceso de aprendizaje por refuerzo autónomo (RLVR con GSPO/GRPO) orientado a tareas de terminal, agentes y flujos de trabajo tipo Hermes. El resultado se distribuye en formato GGUF listo para `llama.cpp`, con cuantizaciones Q4_K_M, Q6_K y Q8_0, además de un borrador MTP independiente para decodificación especulativa y un proyector de visión BF16.

El modelo parte de la arquitectura `qwen4exp` de Qwen4, con 40 capas que combinan 30 capas Gated DeltaNet (atención lineal) y 10 capas de Qwen Sparse Attention, más una tabla de embeddings N-gram por capa (PLE) de 20,5 mil millones de parámetros. La variante A3B indica un esquema de mezcla de expertos con aproximadamente 3 mil millones de parámetros activos por token, lo que permite servir el modelo en hardware de consumo con cuantización Q4_K_M.

La relevancia de esta ficha radica en que documenta un caso de entrenamiento totalmente autónomo sin demostraciones SFT escritas por humanos ni jueces LLM externos, empaquetado para inferencia local con soporte nativo de decodificación especulativa y visión. Es un artefacto experimental de investigación, no un modelo de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen4exp`: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention) con MoE y tabla PLE por capa |
| Parametros totales | 35B (backbone MoE) + 20,5B (tabla PLE); el dato de safetensors del repo indica 28.508.160 tensores/entradas, no parámetros |
| Parametros activos | Aproximadamente 3B por token (variante A3B) |
| Longitud de contexto | Hasta 65.536 tokens en los ejemplos de `llama-server` (`-c 65536`); límite nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (33,05 GiB), Q6_K (47,13 GiB), Q8_0 (55,01 GiB), MTP Q8_0 (1,87 GiB), mmproj BF16 (0,84 GiB), LoRA BF16 (54,39 MiB y 76,89 MiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en FP8 y el adaptador LoRA en BF16 |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de 40 capas que alterna 30 capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente, y 10 capas de Qwen Sparse Attention. Sobre esta estructura se añade una mezcla de expertos con unos 3B de parámetros activos por token y una tabla de embeddings N-gram por capa (PLE) de 20,5B de parámetros y 1.022 tensores, que el convertidor de `llama.cpp` incluye en los GGUF principales. El modelo base es Qwen/Qwen4-35B-A3B-FP8 en su revisión `1207` con soporte MTP.

El entrenamiento se describe como un proceso de RL online multi-turno completamente autónomo: RLVR con variantes GSPO y GRPO, sin demostraciones SFT escritas por humanos y sin jueces LLM externos. El autor reporta un "soup" de checkpoints (`v1_v2_hybrid_champ_soup1025`) fusionado en el modelo base. La innovación destacable es el empaquetado con decodificación especulativa nativa mediante un borrador MTP independiente (`-md`) y un proyector de visión Qwen3-VL ViT (`--mmproj`), además de adaptadores LoRA GGUF independientes para aplicar sobre bases estándar con `--lora`.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 65.536 tokens en la configuración de ejemplo.
- Ejecución de tareas de terminal y agentes: el ajuste RL se orienta a flujos tipo Hermes Agent y Terminal-RSI.
- Soporte de tool calling y function calling a través de plantilla Jinja (`--jinja`).
- Razonamiento multi-paso y agentes autónomos, derivado del entrenamiento por refuerzo online.
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf` (ViT de Qwen3-VL).
- Decodificación especulativa nativa con el borrador MTP Q8_0.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Automatización de tareas de terminal: el ajuste RL específico en terminal permite generar comandos de shell, interpretar salidas y corregir errores en bucles de varios pasos, aprovechando el contexto largo para mantener el historial de la sesión.
- Agentes de operaciones e infraestructura: con tool calling y contexto de 64K, el modelo puede encadenar llamadas a APIs, leer logs y ejecutar acciones correctivas en pipelines de despliegue.
- Asistente de código en local: la cuantización Q4_K_M de 33 GiB cabe en equipos de 48-64 GB de RAM/VRAM, lo que permite usarlo como copiloto de programación sin conexión.
- Análisis de capturas y diagramas: con el proyector de visión BF16 puede interpretar imágenes de terminal, diagramas de arquitectura o capturas de error y traducirlas a texto accionable.
- Servicio de inferencia de baja latencia: la decodificación especulativa MTP y el formato GGUF con `llama-server` permiten desplegar una API compatible con OpenAI en una sola máquina.
- Investigación en RL autónomo: sirve como referencia reproducible de un pipeline RLVR/GSPO/GRPO sin SFT humano, útil para estudiar la estabilidad y los sesgos de este tipo de entrenamiento.
- Prototipado de agentes Hermes: los adaptadores LoRA independientes permiten aplicar el ajuste sobre otras bases Qwen4-35B-A3B sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo fue "auditado y evaluado" de forma autónoma, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere unos 33 GiB (35,49 GB), apto para máquinas de 48-64 GB; con mmap y descarga de la tabla PLE a CPU puede funcionar en 32 GB. Q6_K necesita unos 47 GiB (50,60 GB) y Q8_0 unos 55 GiB (59,07 GB).
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K con contexto largo; RTX 4090 (24 GB) solo es viable con Q4_K_M y descarga parcial a CPU, con penalización de latencia.
- Cabe en GPU de consumo: sí, Q4_K_M en equipos con 48-64 GB de memoria unificada o VRAM (por ejemplo, Apple Silicon de gama alta o configuraciones multi-GPU).
- Opciones de despliegue: `llama.cpp` (`llama-server`/`llama-cli`) con soporte de arquitectura `qwen4exp`; para el FP8 nativo, vLLM o SGLang sobre el repo `rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged`. Variantes MLX para Apple Silicon en repos separados.
- Latencia y throughput: no disponibles. La decodificación especulativa con el borrador MTP Q8_0 está pensada para reducir la latencia de generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Terminal Hermes v2 (este) | 35B MoE + 20,5B PLE, ~3B activos | 65.536 en ejemplos | Apache 2.0 | GGUF, MLX, FP8, LoRA | Ajuste RL autónomo para terminal y agentes |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B MoE, ~3B activos | No disponible | Apache 2.0 | FP8 nativo | Modelo base sin el ajuste RL de terminal |
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged | 35B MoE | No disponible | Apache 2.0 | FP8 fusionado (60,2 GB) | Misma fusión en FP8 para vLLM/SGLang |
| rdsm/qwen4-35b-mlx-oq4e-terminal-hermes | 35B MoE | No disponible | Apache 2.0 | MLX (32,80 GiB) | Misma variante para Apple Silicon |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental de investigación autónoma: el autor advierte explícitamente que debe evaluarse en las tareas propias antes de usarlo en producción.
- Ausencia de SFT humano y de jueces externos: el pipeline RLVR puede producir comportamientos poco alineados o modos de fallo no documentados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de robustez.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá del inglés técnico.
- Sesgos desconocidos: no se documentan sesgos sociales, culturales o de seguridad.
- El contexto máximo real del modelo base no está confirmado; los 65.536 tokens son la configuración de ejemplo, no un límite verificado.
- Requiere una build reciente de `llama.cpp` con soporte nativo de `qwen4exp`; versiones antiguas no cargarán el modelo.
- La tabla PLE de 20,5B de parámetros eleva el consumo de memoria y puede requerir mmap o descarga a CPU en equipos de 32 GB.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del modelo base Qwen4.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rdsm/qwen4-35b-gguf-terminal-hermes
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- FP8 fusionado para vLLM/SGLang: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- Adaptador LoRA BF16: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Variante MLX oQ4e: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4e-terminal-hermes
- Variante MLX oQ4h: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4h-terminal-hermes
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper RLVR (arXiv:2503.14476): https://arxiv.org/abs/2503.14476
- Paper GSPO (arXiv:2507.18071): https://arxiv.org/abs/2507.18071
- Paper GRPO/DeepSeekMath (arXiv:2402.03300): https://arxiv.org/abs/2402.03300
- Paper DPO (arXiv:2503.20783): https://arxiv.org/abs/2503.20783
- Paper Gated DeltaNet (arXiv:2610.22192): https://arxiv.org/abs/2610.22192
- Paper LoRA (arXiv:2203.05482): https://arxiv.org/abs/2203.05482
