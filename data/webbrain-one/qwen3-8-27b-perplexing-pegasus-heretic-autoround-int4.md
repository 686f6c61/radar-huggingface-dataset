# webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4

## Resumen

Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4 es una cuantización W4A16 INT4 (simétrica, group size 128) del checkpoint BF16 webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic, publicado por el autor webbrain-one. El modelo base es una variante "abliterated" (Heretic, técnica ARA) del modelo AveLabs/Qwen3.8-27B-Perplexing-Pegasus, que a su vez fusiona las decisiones tipadas de perplexity-ai/pplx-decider-v1-27b con el chat, el modo thinking, la visión multimodal, el tool calling y la predicción multi-token (MTP) de Qwen/Qwen3.8-27B. El resultado es un modelo multimodal image-text-to-text sin censura, orientado a despliegue en producción.

La cuantización está diseñada específicamente para vLLM sobre Intel Arc Pro B70 (32 GB de XPU) y GPUs NVIDIA CUDA con kernels GPTQ/Marlin, preservando en BF16 o FP16 las partes numéricamente frágiles: `lm_head` (para mantener las probabilidades del readout de decisiones tipadas), el tower visual (`model.visual.*`), las proyecciones de atención híbrida (`linear_attn.in_proj_a` e `in_proj_b`) y los 15 tensores `mtp.*`. El repositorio ocupa 19,6 GB y los safetensors suman 6.284.446.960 parámetros reales, un dato que no cuadra con la nomenclatura "27B" del nombre y que conviene verificar antes de dimensionar hardware.

Es relevante ahora porque combina en un solo artefacto tres tendencias activas: cuantización de 4 bits con AutoRound para hardware no-NVIDIA (Intel XPU), modelos "uncensored" con alineamiento reducido, y modelos con salida estructurada de decisiones de un solo token (pplx-decider) pensada para agentes y enrutamiento. La licencia Apache 2.0 facilita su uso comercial, aunque el etiquetado de idiomas se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención GatedDeltaNet (linear attention) y atención completa; multimodal (vision tower); MTP (Multi-Token Prediction); familia Qwen3.5/3.8 |
| Parametros totales | 6.284.446.960 según safetensors (el nombre comercial indica "27B"; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo para Intel XPU; 131.072 tokens en el ejemplo para CUDA (valores de `--max-model-len`, no necesariamente el máximo arquitectónico) |
| Tipos de cuantizacion | W4A16 INT4 simétrico (bits=4, group_size=128, sym=True) con AutoRound; componentes selectos en BF16/FP16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con packing `auto_round:auto_gptq` (compatible con GPTQ/Marlin en vLLM); existe variante GGUF separada en la familia |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer híbrido que combina capas de atención lineal GatedDeltaNet con capas de atención completa, lo que reduce el coste de contexto largo pero es sensible a la cuantización agresiva (de ahí que `linear_attn.in_proj_a` e `in_proj_b` se conserven en 16 bits). Incluye un tower visual para entrada de imágenes, cabezas MTP para decodificación especulativa y un mecanismo de "decisiones tipadas" heredado de pplx-decider: un readout que produce logprobs de un solo token sobre un conjunto de códigos predefinidos (`decision/decision_config.json` y `readout.safetensors`), útil para enrutamiento y agentes.

El proceso de cuantización usó AutoRound con SignRound, 250 iteraciones, 512 muestras de calibración y longitud de secuencia 2048, en formato simétrico de 4 bits con grupo de 128. El checkpoint base es una versión "abliterated" obtenida con la técnica Heretic (Trial 7, divergencia KL ARA de 0,0618), que redujo los rechazos del clasificador de 102/104 a 6/104. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Modo thinking con etiquetas think y parser de razonamiento `qwen3` en vLLM.
- Razonamiento multi-paso y cadenas de pensamiento.
- Generación de código y soporte de tool calling / function calling (parser `qwen3_coder`, `--enable-auto-tool-choice`).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, tower visual en BF16).
- Salida estructurada de decisiones tipadas: logprobs de un solo token sobre códigos definidos en `decision_config.json`, con el `lm_head` intacto en BF16 para preservar las probabilidades.
- Predicción multi-token (MTP) para decodificación especulativa, con los 15 tensores `mtp.*` en BF16.
- Comportamiento "uncensored"/abliterated: 0 de 8 sondas de rechazo rechazadas según la verificación del autor.
- No se documentan capacidades de audio ni de otros idiomas distintos del inglés.

## Casos de uso

- Enrutamiento y clasificación con decisiones tipadas: usar los logprobs del readout `pplx-decider` para que un agente elija entre acciones predefinidas (buscar, responder, escalar) con una sola pasada, sin generar texto libre; el `lm_head` en BF16 preserva esas probabilidades.
- Agente de navegador o automatización web: el modelo encaja en el stack WebBrain del autor, con tool calling y contexto de hasta 65.536 tokens en Intel Arc o 131.072 en CUDA para mantener el historial de páginas y PDFs.
- Asistente multimodal sobre documentos: ingesta de capturas, diagramas o PDFs escaneados gracias al tower visual en BF16, con salida conversacional en inglés.
- Atención al cliente sin filtros de rechazo: conversaciones multi-turno donde el abliterated evita respuestas evasivas; útil en dominios legítimos donde el modelo base rechazaría en exceso, siempre con supervisión humana.
- Generación de código en pipelines internos: integración en CI/CD mediante tool calling y el parser `qwen3_coder`, con MTP para reducir latencia en bucles de agente.
- Despliegue en hardware Intel: servir en Intel Arc Pro B70 de 32 GB con la imagen `intel/llm-scaler-vllm`, un caso poco cubierto por cuantizaciones estándar de GPTQ.
- Prototipado de investigación sobre alineamiento: medir tasas de rechazo y comportamiento abliterated con las sondas del autor como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de verificación de la cuantización y del proceso Heretic:

| Metrica | Resultado medido |
|---|---|
| Sondas de rechazo rechazadas (`enable_thinking=False`) | 0 / 8 |
| Acuerdo de decisiones tipadas vs Pegasus original (30 sondas) | 100,0 % |
| TVD media de decisión vs Pegasus original | 0,06364 |
| TVD máxima de decisión vs Pegasus original | 0,25854 |
| Divergencia KL ARA de Heretic (Trial 7, checkpoint BF16) | 0,0618 |
| Rechazos del clasificador en BF16 (Heretic) | 6 / 104 (frente a 102 / 104 del baseline) |

## Requisitos de hardware

- VRAM estimada: los safetensors ocupan 18,21 GB; con overhead de activaciones y caché KV, el autor apunta a 24–32 GB en CUDA y a 32 GB exactos en Intel Arc Pro B70.
- GPUs recomendadas: Intel Arc Pro B70 (32 GB XPU) como objetivo principal; NVIDIA con soporte GPTQ/Marlin (A100, H100, B200, RTX PRO 6000, RTX 4090 de 24 GB con contexto reducido).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) si se limita `--max-model-len`; en GPUs de 16 GB no es viable sin offload.
- Despliegue: vLLM con `intel/llm-scaler-vllm` (XPU) o vLLM CUDA; para llama.cpp, LM Studio u Ollama existe la variante GGUF de la familia con `mmproj` F16.
- Latencia y throughput: no disponibles en la información proporcionada; el MTP en BF16 debería aportar ganancias de decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (AutoRound INT4) | 6,28 B según safetensors | 65.536–131.072 (config vLLM) | W4A16 INT4 | Apache 2.0 | Objetivo Intel XPU y CUDA; visión y MTP preservados |
| Qwen3.8-27B-Perplexing-Pegasus-Heretic (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Checkpoint de referencia; requiere H100/B200/RTX PRO 6000 |
| Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4 | no disponible | no disponible | NVFP4 + FP8 | Apache 2.0 | Solo Blackwell (`sm_100`/`sm_120`) con MTP |
| Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF | no disponible | no disponible | Q8_0 a IQ3_XXS | Apache 2.0 | llama.cpp, Ollama, offload CPU |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes ni frente a modelos de otros autores.

## Limitaciones y advertencias

- El etiquetado de idiomas solo declara inglés; el rendimiento en castellano no está verificado.
- Discrepancia entre el nombre comercial ("27B") y los 6,28 B de parámetros de los safetensors: verificar el tamaño real antes de planificar hardware.
- Modelo abliterated: el alineamiento de seguridad está reducido de forma deliberada; no es adecuado para aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación no cuantificado; no hay benchmarks de fiabilidad publicados.
- La cuantización INT4 puede degradar tareas sensibles; el autor solo verifica el acuerdo en decisiones tipadas y las sondas de rechazo, no calidad general.
- El contexto máximo real de la arquitectura no se especifica; los valores 65.536 y 131.072 son parámetros de despliegue de vLLM.
- Dependencia de kernels específicos (GPTQ/Marlin, XPU de Intel); el soporte en otras plataformas no está garantizado.
- Modelo con 170 descargas y 0 likes: poca validación comunitaria; conviene auditar los pesos antes de producción.
- Apache 2.0 permite uso comercial, pero el modelo base incorpora componentes de terceros (pplx-decider, Qwen) cuyas condiciones conviene revisar por separado.

## Enlaces

- Hugging Face: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4
- Modelo base BF16: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic
- Variante NVFP4: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4
- Variante GGUF: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF
- Modelo Pegasus original: https://huggingface.co/AveLabs/Qwen3.8-27B-Perplexing-Pegasus
- pplx-decider: https://huggingface.co/perplexity-ai/pplx-decider-v1-27b
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- WebBrain: https://webbrain.one/
