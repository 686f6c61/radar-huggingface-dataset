# renatoschust/agentmujo-qwen3.5-9b-bos

## Resumen

AgentMujo Qwen3.5-9B BOS es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-9B, desarrollado por renatoschust dentro de la línea de trabajo `agentmujo-training`. Su objetivo es especializar un modelo de 9.400 millones de parámetros en el uso de herramientas (function calling) y en comportamiento agéntico de terminal para el idioma bosnio, un caso de uso poco cubierto por los modelos generalistas. El adaptador se entrenó sobre LUMI-G con GPUs AMD MI250X y ROCm 7.2, lo que lo convierte también en una prueba de viabilidad de entrenamiento en hardware AMD.

La relevancia del modelo reside en su enfoque: en lugar de un ajuste generalista, se entrena sobre un subconjunto equilibrado de 32.660 filas que combina datos de function calling, agentes, verificación y seguridad con núcleo de conocimiento en bosnio, RAG y código. El resultado principal reportado es una sonda de formato en la que el modelo emite 5 de 5 llamadas canónicas con el dialecto XML `<tool_call><function=...>` definido en la configuración de herramientas del proyecto, en bosnio.

Se distribuye en dos artefactos: el adaptador LoRA (con los embeddings completos, unos 2,56 GB) y los pesos fusionados en bf16 (6 shards, aproximadamente 18 GB). La licencia es Apache-2.0, heredada del modelo base. Es un modelo de investigación con un entrenamiento muy corto (200 pasos, en torno a 0,1 épocas), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B), ajuste mediante LoRA |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max_length 2048) |
| Tipos de cuantizacion | no disponible en este release; se anuncia GGUF Q8_0 como siguiente paso |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y pesos fusionados bf16 en 6 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9.400 millones de parámetros, y se ajusta con LoRA de rango 64 y alpha 128, con dropout 0,05. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, además de `embed_tokens`. `lm_head` queda excluido porque TRL 1.x lo rechaza al pasar el log-prob directamente por `lm_head.weight`, y `modules_to_save` está desactivado. Incluir los embeddings es una hipótesis explícita del autor: comprobar si el formato de tool calling no se instala porque el LoRA no toca la ruta de embeddings; en una T4 el camino de embeddings agotó la memoria tres veces, mientras que en un GCD de MI250X de 64 GB pasó.

El entrenamiento utilizó el dataset `shaban2024/agentmujo-joint-01`, split `joint_v0.43`, un subconjunto equilibrado de 32.660 filas con todos los datos de function calling, agentes, verificación y seguridad, más núcleo de bosnio, conocimiento, RAG y código con límite de muestras. Se realizaron 200 pasos de optimizador con batch efectivo de 16, learning rate 1e-4 con decaimiento coseno, bf16, gradient checkpointing y longitud máxima de 2048. La duración fue de 4.878 segundos (unos 81 minutos) en un solo GCD de MI250X, con un pico de VRAM de 22,33 GB. La pérdida final de entrenamiento fue 1,011 (último log 0,783), la de evaluación 1,290 y la precisión de tokens en evaluación 0,734. No se reporta RLHF ni DPO en esta versión; el DPO se plantea como siguiente paso.

## Capacidades

- Generación de texto en bosnio con especialización en terminología técnica de sistemas y terminal.
- Function calling con el dialecto XML canónico `<tool_call><function=...>`, validado en 5 de 5 casos de la sonda de formato.
- Comportamiento agéntico de terminal: las herramientas de ejemplo incluyen `service_status`, `disk_usage`, `process_list`, `network_status`, `port_check` y `package_install`.
- Verificación y comprobaciones de seguridad dentro del flujo agéntico, según la composición del dataset de entrenamiento.
- Recuperación aumentada (RAG) y generación de código, presentes en el subconjunto de entrenamiento.
- Capacidades multilingües limitadas al bosnio como idioma declarado; el resto de idiomas del modelo base no se declaran soportados en esta ficha.
- No se reporta modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Automatización de operaciones en terminal: el modelo traduce instrucciones en bosnio a llamadas de herramienta estructuradas (`disk_usage`, `process_list`, `service_status`), lo que permite construir asistentes de administración de sistemas para equipos que trabajan en ese idioma.
- Asistentes de soporte técnico en bosnio: con el formato de tool calling estable, puede encadenar consultas de estado de red o de puertos antes de responder al usuario, reduciendo respuestas especulativas.
- Integración en pipelines de agentes: el dialecto XML validado permite conectarlo a orquestadores que ya parsean `<tool_call>` sin reentrenar el prompt de sistema.
- Evaluación de hardware AMD para fine-tuning: el registro de entrenamiento en MI250X con ROCm 7.2 y 22,33 GB de pico sirve como referencia para planificar ajustes LoRA de modelos de 9B en esa plataforma.
- Investigación sobre instalación de formato: al incluir `embed_tokens` en los targets, es un caso de estudio reproducible sobre si el tool calling requiere tocar la ruta de embeddings.
- Base para un ajuste posterior: el adaptador puede servir como punto de partida para una ejecución más larga (600-1.500 pasos) o para DPO, según los siguientes pasos declarados por el autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Sonda de formato (5 prompts de `joint_v0.43/valid`) | 5/5 llamadas canónicas `<tool_call><function=...>` | Con `benchmark/system_spec_bs.txt` |
| Pérdida de entrenamiento | 1,011 (último log 0,783) | 200 pasos |
| Pérdida de evaluación | 1,290 | Split de validación |
| Precisión de tokens en evaluación | 0,734 | Split de validación |
| AgentMujo-Bench (48 casos) | no ejecutado | Pendiente según el autor |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. El dato de ScreenSpot-Pro (1.355/1.581 = 85,71 %) corresponde al benchmark de GUI-grounding de la línea de computer-use del autor, no a este modelo concreto, y no debe atribuirse a él.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 18-19 GB solo para pesos, más caché KV; el repo fusionado ocupa unos 18 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-11 GB; en 4 bits, en torno a 6-7 GB (estimaciones a partir del tamaño de parámetros, no verificadas por el autor).
- GPU de datacenter recomendadas: A100 40/80 GB, H100, MI250X (plataforma de entrenamiento) y MI300X.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 ajustado y en RTX 3090; en tarjetas de 12-16 GB requiere cuantización, que este release no incluye.
- Despliegue: transformers con PEFT para el adaptador; vLLM o TGI para los pesos fusionados; llama.cpp u Ollama quedan pendientes de la conversión GGUF Q8_0 anunciada.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (4.878 s en un GCD de MI250X).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMujo Qwen3.5-9B BOS | 9,41 B | no disponible | Tool calling y agentes en bosnio | Apache-2.0 | Hugging Face (adaptador y fusionado) |
| Qwen/Qwen3.5-9B | 9 B (aproximado) | no disponible | Generalista multilingüe | Apache-2.0 | Hugging Face |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | 9 B (aproximado) | no disponible | Bosnio, cuantizado Q8 | no disponible | Hugging Face |
| agentmujo-qwen3-vl-30b-a3b-lora | 30 B (MoE, aproximado) | no disponible | Agentes con visión | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, especialización y licencia.

## Limitaciones y advertencias

- Entrenamiento muy corto: 200 pasos equivalen a aproximadamente 0,1 épocas sobre 32.660 muestras, y la pérdida seguía bajando; el modelo no está convergido.
- El gate completo de AgentMujo-Bench (48 casos) no se ha ejecutado; la única evidencia de calidad es una sonda de 5 prompts.
- El formato de tool calling puede degradarse fuera de las herramientas y el prompt de sistema vistos en entrenamiento.
- Idioma limitado al bosnio: no se declara soporte fiable en castellano ni en otros idiomas, aunque el modelo base sea multilingüe.
- Riesgo de alucinación en conocimiento factual y en parámetros de herramientas no cubiertos por el dataset.
- No hay versión GGUF en este release, lo que limita el despliegue en hardware de consumo.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el estado de investigación y la falta de evaluación completa desaconsejan producción sin validación propia.
- El dato de ScreenSpot-Pro pertenece a otro proyecto del autor y no avala el rendimiento de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos
- Adaptador LoRA: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora
- Sonda de formato: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora/blob/main/format_probe.json
- Datos de entrenamiento: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-lumi-data
- Dataset: https://huggingface.co/datasets/shaban2024/agentmujo-joint-01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida en bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Versión GGUF: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-gguf
- Variante posterior: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-2026-11-05
- Variante con visión: https://huggingface.co/renatoschust/agentmujo-qwen3-vl-30b-a3b-lora
- Repositorio de entrenamiento: https://github.com/gamai-io/agentmujo-training
- Repositorio del benchmark de computer-use: https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
