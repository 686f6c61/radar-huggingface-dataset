# qingshanyuluo/HLJ

## Resumen

HLJ (identificador interno `gemma4-parity-dpo-v3`) es un adaptador LoRA de tipo PEFT para generación de texto conversacional, construido sobre el modelo base `google/gemma-4-31B-it`. Lo desarrolla el usuario `qingshanyuluo` y está orientado a un caso de uso muy concreto: chat de compañía en línea (companion chat) con énfasis en conversaciones multi-turno largas y en evitar respuestas evasivas o condescendientes. El repositorio no contiene pesos completos del modelo base, sino los adaptadores LoRA de dos etapas (SFT y DPO) junto con scripts de fusión y recetas de entrenamiento.

El modelo se distribuye como adaptador PEFT en formato safetensors, con un adaptador principal de rango `r=16` y `alpha=32` (468 MB) y un adaptador de la etapa SFT de rango `r=32` y `alpha=64` (980 MB). La arquitectura subyacente es `Gemma4ForConditionalGeneration` (31B denso en bf16), por lo que hereda las capacidades multimodales y de contexto del modelo base de Google. El entrenamiento combina SFT sobre conversaciones de supervivencia de 30 o más turnos y un ajuste DPO con pares de preferencia verificados por jurado doble ciego.

Es relevante ahora porque documenta de forma inusualmente detallada una metodología de alineación para chat de compañía (on-policy DPO con reparaciones dirigidas, métricas de conservación de longitud y de tasa de signos de interrogación), y porque publica las recetas y scripts completos, lo que permite reproducir el pipeline. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base Gemma, que puede imponer restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (`Gemma4ForConditionalGeneration`), adaptador LoRA (PEFT) |
| Parámetros totales | 31B (modelo base); adaptador DPO: 468 MB; adaptador SFT: 980 MB |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (los adaptadores se publican en bf16/safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (verificar condiciones del modelo base Gemma) |
| Formato de pesos | safetensors (adaptadores PEFT LoRA); scripts de fusión a BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B parámetros en bf16 (`Gemma4ForConditionalGeneration`), que incluye torre de visión según el script de fusión, que preserva explícitamente dicha torre. Sobre él se aplica un pipeline de dos etapas. La etapa 1 (SFT) entrena un LoRA de rango `r=32` y `alpha=64` sobre más de 50.000 conversaciones de "supervivencia" de al menos 30 turnos, generando el adaptador `gemma4-parity-sft-v1`. La etapa 1.5 fusiona sin pérdida ese adaptador con el modelo base en BF16 (7 shards, 62,5 GB) para obtener `oscar-parity-sft-v1`. La etapa 2 aplica DPO con un LoRA de rango `r=16` y `alpha=32` sobre 1.242 pares de preferencia verificados por un jurado doble ciego de 4 votos con intercambio de posición (Gemini y GPT), sin filtros regex.

Los hiperparámetros de la etapa DPO incluyen `lr = 1.2e-5` con decaimiento coseno, `warmup_ratio = 0.1`, `rl_beta = 0.1`, `dpo_label_smoothing = 0.05`, `max_grad_norm = 0.5`, batch global de 8 mediante `micro_batch_size = 1` y `gradient_accumulation_steps = 2`, con 146 pasos por época sobre 4 GPUs NVIDIA B300. El conjunto de datos combina herencia de la fundación (597 pares, 48,07 %), reparaciones on-policy dirigidas con N=24 (406 pares, 32,69 %) y anclas de supervivencia de 30 o más turnos (239 pares, 19,24 %). Se documentan métricas de conservación de distribución física: longitud media elegida de 57,58 caracteres frente a 55,07 rechazada (gap medio de +2,51 caracteres) y tasa de signos de interrogación finales del 15,30 % en elegidas frente al 18,28 % en rechazadas. La convergencia parte de `eval_loss = 0.6931` y `eval_rewards/margins = 0.0` en el paso 0.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en conversaciones de 30 o más turnos.
- Chat de compañía (companion) y roleplay, con guardarraíles entrenados contra respuestas evasivas, condescendientes o con formato filtrado.
- Razonamiento conversacional orientado a mantener coherencia y longitud de respuesta adecuada (evita respuestas planas demasiado cortas o largas evasivas).
- Capacidades multimodales heredadas del modelo base Gemma 4 (torre de visión preservada en la fusión), aunque no se documentan explícitamente en la model card.
- Plantilla de chat Jinja de producción con el modo de razonamiento (etiquetas think) desactivado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Chat de compañía en producción: el modelo está entrenado específicamente para conversaciones largas de acompañamiento con anclas de supervivencia de 30 o más turnos, lo que lo hace adecuado para asistentes conversacionales que deben mantener coherencia y tono a lo largo de sesiones extensas.
- Moderación de tono en atención al cliente: los guardarraíles anti-condescendencia y anti-evasiva permiten desplegarlo en conversaciones donde el usuario es breve o frustrado, evitando respuestas tipo interrogatorio o "ganátelo".
- Sistemas de roleplay y entretenimiento: la etapa SFT sobre conversaciones de supervivencia y la etapa DPO sobre pares de preferencia ajustan el estilo hacia respuestas naturales y no planas, útil en plataformas de personajes conversacionales.
- Investigación en alineación: el repositorio publica recetas Axolotl, scripts de fusión sin pérdida, manifiestos de dataset y la trayectoria completa de métricas (paso 0 a 146), lo que permite reproducir y auditar el pipeline DPO on-policy.
- Evaluación de metodologías de preferencia: los 1.242 pares verificados por jurado doble ciego con intercambio de posición sirven como referencia para estudiar sesgos de posición en anotación automática.
- Despliegue con vLLM: el repositorio incluye una tabla de rutas de router de producción (`router_routes.json`) para vLLM en el puerto 8000, lo que facilita integrarlo en infraestructura de serving existente.
- Fine-tuning adicional sobre el adaptador: al ser un adaptador PEFT ligero (468 MB), se puede componer o continuar entrenando sobre el modelo base fusionado sin reentrenar los 31B completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento (pérdida de evaluación, entropía, márgenes de recompensa) y de conservación del dataset, no resultados en MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- El adaptador DPO ocupa 468 MB y el SFT 980 MB; el modelo base completo en bf16 requiere aproximadamente 62,5 GB (7 shards), según el manifiesto de fusión.
- Para inferencia en bf16 del modelo fusionado se necesitan al menos 2 GPUs de 40 GB o una GPU de 80 GB (A100 80GB, H100 80GB, B300). El entrenamiento documentado usó 4 GPUs NVIDIA B300.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en bf16 sin cuantización; con cuantización de 4 bits podría intentarse, pero no se documentan recetas de cuantización en la información disponible.
- Opciones de despliegue: vLLM (el repositorio incluye tabla de router para vLLM en el puerto 8000), Axolotl para entrenamiento, y PEFT para carga de adaptadores. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HLJ (este modelo) | 31B base + LoRA | No disponible | Apache 2.0 (verificar base Gemma) | Hugging Face, 0 descargas | Adaptador DPO para companion chat en inglés |
| google/gemma-4-31B-it | 31B | No disponible | Términos Gemma | Hugging Face (oficial) | Modelo base instruct; HLJ parte de él |
| Alternativas de companion chat de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de rendimiento de HLJ no se han publicado.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un adaptador sobre un modelo base, hereda los sesgos y riesgos de alucinación de `google/gemma-4-31B-it`, que no se documentan en la model card.
- La licencia del adaptador es Apache 2.0, pero el uso comercial está condicionado por los términos del modelo base Gemma de Google; conviene revisarlos antes de producción.
- El entrenamiento está muy especializado en chat de compañía y conversaciones largas; puede degradar el rendimiento en tareas de código, matemáticas o razonamiento formal respecto al modelo base.
- El modo de razonamiento (etiquetas think) está desactivado en la plantilla de producción, lo que puede limitar tareas que requieran razonamiento explícito.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad; los resultados de entrenamiento no están contrastados con benchmarks independientes.
- El pipeline DPO usa un jurado automático (Gemini y GPT) para verificar preferencias, lo que puede introducir sesgos del propio jurado en el comportamiento final.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/qingshanyuluo/HLJ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
