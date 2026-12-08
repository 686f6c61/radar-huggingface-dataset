# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi

## Resumen

Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi es un checkpoint cuantizado de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen de Alibaba y publicado bajo licencia Apache 2.0. Esta variante concreta la distribuye el usuario quant-mind y combina dos operaciones: la cuantización AutoRound INT4 (W4A16, grupos de 32) del checkpoint original y la fusión de un adaptador LoRA entrenado con GRPO para el agente de programación pi, de modo que no es necesario cargar LoRA en tiempo de servicio.

El resultado está optimizado para dos RTX 3090 (arquitectura sm_86) con tensor parallelism 2, y alcanza 318,3 tok/s de decodificación a 8k de contexto y 8.571 tok/s de prefill en frío a 32k, ocupando 19,1 GiB de VRAM por GPU. El adaptador pi reduce entre un 36% y un 47% los tokens de salida del modelo base en esfuerzo de razonamiento xhigh, sin degradación estadísticamente significativa de precisión según la model card del adaptador.

El checkpoint declara 56.957.479.571 parámetros reales en safetensors (frente a los 35B nominales del nombre, que probablemente se refieren a los parámetros activos), un repositorio de 67,6 GB y soporte para decodificación especulativa mediante una cabeza MTP con vocabulario de borrador de 65.536 filas. Es relevante para quienes despliegan agentes de código en hardware consumer de gama alta con requisitos estrictos de latencia y coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención completa y Gated DeltaNet; cabeza MTP para decodificación especulativa |
| Parámetros totales | 56.957.479.571 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica 35B-A3B, es decir, 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible (el pool KV medido soporta 628.494 tokens con la configuración de servicio indicada) |
| Tipos de cuantización | AutoRound INT4 W4A16 grupo 32 en expertos enrutados; GPTQ INT4 grupo 32 en lm_head; BF16 en atención, Gated DeltaNet, expertos compartidos y PLE |
| Idiomas soportados | no disponible (la model card menciona una prueba en portugués de Brasil, pero no una lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (GPTQ/AutoRound) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con dos tipos de capas: diez capas de atención completa y capas con Gated DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional en contextos largos. Incluye expertos compartidos además de los expertos enrutados, y una cabeza MTP (multi-token prediction) que actúa como borrador para decodificación especulativa. La información disponible no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

Sobre esa base, este checkpoint aplica dos transformaciones. Primero, cuantización AutoRound INT4 con grupos de 32 sobre los expertos enrutados, y GPTQ INT4 con grupos de 32 sobre el lm_head, recalibrado sobre las propias salidas del modelo. Segundo, la fusión del adaptador pi (LoRA entrenado con GRPO para el agente de programación pi en esfuerzo xhigh) únicamente en las proyecciones q_proj, k_proj, v_proj y o_proj de las diez capas de atención completa, en BF16. La fusión se calcula como W' = W + (64/32)·B·A en fp32 y se redondea una sola vez a BF16; los tensores no afectados son idénticos byte a byte al checkpoint sin adaptador. El adaptador solo actúa sobre pesos BF16, por lo que no se recuantizó nada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modos de esfuerzo de razonamiento (off, low, high, xhigh), mapeados desde los nombres de OpenAI (none, minimal, medium, max).
- Generación de código y uso como agente de programación mediante el adaptador pi, entrenado específicamente para el agente pi de earendil-works.
- Tool calling y function calling, con parser de tool calls qwen3_coder y parser de razonamiento qwen3 en vLLM.
- Continuación de resultados de herramientas y streaming en llamadas a herramientas (probado con 4/4 aciertos exactos en una prueba de tool-call hostil a shell).
- Llamadas a herramientas opcionales: 9/10 positivos y 10/10 controles en la evaluación del autor.
- Decodificación especulativa mediante cabeza MTP con vocabulario de borrador de 65.536 filas, compatible con un drafter externo DFlash2.
- Generación de texto largo sin repetición excesiva: 0% de 8-gramas repetidos en un ensayo de 1.300 palabras en portugués de Brasil.
- Capacidades multilingües: no se documenta una lista oficial de idiomas; solo hay evidencia puntual en portugués.

## Casos de uso

- Agente de programación autónomo en producción: el adaptador pi está entrenado para el agente pi y reduce entre un 36% y un 47% los tokens de salida en esfuerzo xhigh, lo que abarata las ejecuciones largas de agentes que iteran sobre un repositorio. Se sirve con vLLM y el chat template chat_template.agents.jinja, sin LoRA en tiempo de ejecución.
- Asistente de código en IDE con latencia estricta: con 318,3 tok/s de decodificación a 8k de contexto en dos RTX 3090, es viable para autocompletado y generación de parches en flujos interactivos donde el usuario espera respuesta en segundos.
- Automatización de tareas de shell y DevOps: la prueba de tool-call hostil a shell (4/4 exactos) y la continuación de resultados de herramientas indican que el modelo puede encadenar comandos y procesar su salida en pipelines de CI/CD o scripts de mantenimiento.
- Procesamiento de documentos largos: el pool KV de 628.494 tokens con la configuración de servicio probada permite analizar repositorios, expedientes o corpus extensos en una sola sesión, apoyándose en las capas Gated DeltaNet para contener el coste de atención.
- Generación de contenido multilingüe: la prueba de ensayo en portugués sin repetición de 8-gramas sugiere uso para redacción larga en lenguas romances, aunque la cobertura oficial de idiomas no está documentada.
- Despliegue en hardware consumer de gama alta: al caber en 2× RTX 3090 a 270 W con 19,1 GiB por GPU, permite montar un servicio de agentes de código en infraestructura propia sin GPUs de centro de datos.
- Evaluación e investigación de cuantización: al incluir scripts de reproducción (reproduce/merge_lora.py, merge_stats.json) y estadísticas por tensor, sirve como referencia para estudiar el impacto de AutoRound INT4 y de la fusión de LoRA en modelos MoE.

## Benchmarks y rendimiento

| Métrica | Este checkpoint | Sin adaptador |
|---|---:|---:|
| Decodificación a 8k de contexto | 318,3 tok/s (una ejecución) | 332,2 tok/s (mediana de 5, rango 307–342) |
| Prefill en frío a 32k | 8.571 tok/s | 8.984 tok/s |
| VRAM pico por GPU | 19,1 / 19,0 GiB | 19,0 / 19,0 GiB |
| Pool KV | 628.494 tokens | 626.866 tokens |

Medido el 2026-12-07 en 2× RTX 3090 a 270 W, TP2, drafter DFlash2, un solo stream. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card indica explícitamente que el ahorro de tokens y la precisión del adaptador no se volvieron a medir sobre este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada: 19,1 GiB por GPU en la configuración probada (TP2, kv-cache fp8, block-size 2304, engram-config con disk_offload activado). El repositorio pesa 67,6 GB, por lo que en una sola GPU haría falta al menos ese espacio más el overhead de caché KV.
- GPUs recomendadas: 2× RTX 3090 (sm_86) es el objetivo declarado; GPUs con más VRAM (A100, H100, RTX 4090) deberían funcionar, pero no hay mediciones publicadas para ellas.
- Cabe en GPU consumer: sí, en 2× RTX 3090. En una sola RTX 3090 (24 GiB) no cabe con esta configuración; en una RTX 4090 (24 GiB) tampoco sin reducir contexto o usar offload.
- Despliegue: vLLM 0.34.0 con los parches locales Qwen4 publicados junto a quant-mind/Qwen4-35B-A3B-SM86-Fast (qwen4_exp-aux-hidden-states, qwen4_exp-quant-head-draft-vocab). Configuración probada: TP2, kv-cache-dtype fp8, block-size 2304, engram-config {"disk_offload":true}, tool-call-parser qwen3_coder, reasoning-parser qwen3, chat template chat_template.agents.jinja y drafter DFlash2 con 7 tokens especulativos. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 318,3 tok/s de decodificación a 8k y 8.571 tok/s de prefill a 32k en el setup indicado, un solo stream.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B AutoRound W4G32 SM86-Fast + pi) | 56.957.479.571 reales | no disponible | INT4 W4A16 grupo 32 + BF16 parcial | apache-2.0 | Hugging Face, 0 descargas |
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32 | mismos que la base | no disponible | AutoRound INT4 grupo 32 | apache-2.0 | Hugging Face |
| quant-mind/Qwen4-35B-A3B-SM86-Fast | mismos que la base | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos según nombre | no disponible | BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a alternativas de otros fabricantes; la información proporcionada solo permite comparar variantes del mismo modelo base.

## Limitaciones y advertencias

- El adaptador pi solo fue entrenado y evaluado en esfuerzo xhigh; la model card del adaptador reporta puntuaciones inferiores al modelo base en esfuerzos high y low, por lo que usar otros niveles de razonamiento puede degradar la precisión.
- El ahorro de tokens y la precisión del adaptador no se volvieron a medir sobre este checkpoint cuantizado; los datos de la model card del adaptador corresponden a BF16 con LoRA en tiempo de ejecución.
- La cuantización INT4 de expertos y lm_head introduce pérdida de precisión no cuantificada en la información disponible; conviene validar la calidad en la tarea concreta antes de producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en este checkpoint.
- Sesgos conocidos: no documentados en la información proporcionada.
- Cobertura de idiomas no documentada; solo hay evidencia puntual en portugués de Brasil, sin lista oficial.
- Dependencia de parches locales de vLLM 0.34.0 (qwen4_exp-aux-hidden-states, qwen4_exp-quant-head-draft-vocab) y de una configuración de servicio muy específica; no hay soporte documentado para otros runtimes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07; es un artefacto reciente sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia del adaptador pi y del modelo base en PROVENANCE.md antes de redistribuir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Variante sin adaptador: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32
- Variante SM86-Fast con parches vLLM: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Drafter DFlash2: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
- Repositorio del agente pi: https://github.com/earendil-works/pi
