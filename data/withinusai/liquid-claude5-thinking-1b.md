# WithinUsAI/Liquid.Claude5.Thinking.1B

## Resumen

Liquid.Claude5.Thinking.1B es un ajuste fino (fine-tune) de dos fases sobre el modelo base LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por WithinUsAI. El modelo hereda la arquitectura LFM2 de Liquid AI (1.170.340.608 parámetros en bfloat16) y ha sido entrenado mediante destilación de trazas de razonamiento y de agentes procedentes de múltiples datasets de tipo Claude (Sonnet 4.5/4.6, Opus 4.6/4.7/4.8 y trazas "Fable 5"), con el objetivo de transferir patrones de razonamiento estructurado y uso de herramientas a un modelo compacto de ~1,2B parámetros.

La característica más distintiva es su modo de razonamiento permanente: la plantilla de chat (`chat_template.jinja`) antepone etiquetas think en cada generación y no existe modo "off". El nivel de esfuerzo se controla mediante la variable `reasoning_effort` con cuatro valores (`med`, `high` por defecto, `xhigh`, `xhyper`). El modelo se distribuye como un único fichero `model.safetensors` en bfloat16 (2340,7 MB) y está pensado para despliegues ligeros con soporte de tool calling en formato LFM.

Es relevante ahora porque demuestra la viabilidad de destilar trazas de razonamiento y de agentes de modelos frontera en arquitecturas de ~1B parámetros, un patrón cada vez más habitual para ejecutar agentes locales con requisitos de hardware mínimos. La licencia LFM Open License v1.0 permite uso comercial condicionado a un umbral de ingresos de 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (modelo base LiquidAI/LFM2.5-1.2B-Thinking; transformer con capas de atención y convolucionales, según nombres de módulos q_proj/k_proj/v_proj/out_proj/in_proj) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible explícitamente; el entrenamiento descartó ejemplos de más de 8192 tokens, lo que sugiere una ventana de al menos 8192 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene bfloat16; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a umbral de ingresos de 10M USD) |
| Formato de pesos | safetensors (bfloat16, fichero único `model.safetensors`, 2340,7 MB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking y se ajusta en dos fases mediante LoRA (r=64, alpha=128, dropout=0.05) aplicado a las capas lineales de atención, convolucionales y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2`, `w3`), con la base congelada en fp16 y el adaptador en fp32, fusionado en el modelo bf16 completo en cada guardado. El entrenamiento se realizó en Kaggle T4 con `chunked_sdpa` y autocast fp16.

La Fase 1 destiló trazas de razonamiento de Claude (datasets TeichAI de Sonnet 4.5, Opus 4.5, Opus 4.6, Sonnet 4.6, Opus 4.7 y Opus 4.8): 447 pasos de optimizador y 5.985.160 tokens de pérdida. La Fase 2 destiló trazas de agentes "Fable 5" (datasets greghavens, lordx64, armand0e, AlinCiocan, drkylj, atmike): 670 pasos, 2.742.808 tokens de pérdida, 10.708 ejemplos entrenados en 1 época (semilla 1147), con 667 ejemplos descartados por superar 8192 tokens. La pérdida se calcula únicamente sobre el turno final del asistente más `<|im_end|>`, incluyendo 1.243.101 tokens de razonamiento supervisado dentro del bloque think. Los objetivos supervisados están sincronizados con think: exactamente un bloque think por ejemplo, con razonamiento real textual donde la fuente lo tenía y bloque vacío donde no, sin inventar etiquetas de esfuerzo. Se sustituyeron 0 prompts de sistema que nombraran otro modelo o proveedor.

## Capacidades

- Generación de texto conversacional con razonamiento estructurado permanente (etiquetas think siempre activas).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con cuatro niveles: `med`, `high` (por defecto), `xhigh`, `xhyper`.
- Tool calling / function calling en formato LFM (conversión desde XML `<tool_use>` de ChatML en 1246 casos durante el entrenamiento).
- Razonamiento multi-paso y trazas de agentes (entrenado con sesiones de Claude Code y trazas agénticas).
- Capacidades de codificación y depuración (dataset de trazas de coding and debugging).
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo de razonamiento desactivable: no existe; el pensamiento está permanentemente activado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes locales de bajo coste: el modelo puede ejecutar bucles de razonamiento multi-paso con tool calling en formato LFM, adecuado para entornos donde no se quiere depender de APIs externas por privacidad o coste, gracias a sus ~1,2B parámetros.
- Asistentes de código en IDE: entrenado con trazas de Claude Code y coding/debugging, puede integrarse en extensiones de editor para sugerir correcciones y explicar errores con razonamiento explícito visible.
- Automatización de tareas de depuración: con trazas de depuración en el dataset, puede analizar mensajes de error y proponer pasos de diagnóstico secuenciales en pipelines de CI/CD.
- Prototipado rápido de aplicaciones conversacionales: su tamaño permite desplegarlo en una sola GPU consumer para pruebas de concepto con la plantilla de chat de razonamiento permanente.
- Generación de trazas de razonamiento sintéticas: al producir bloques think estructurados, puede usarse para generar datos de entrenamiento para modelos mayores o para evaluar la calidad de razonamiento en dominios concretos.
- Educación y análisis de razonamiento: el bloque think visible permite inspeccionar el proceso de razonamiento del modelo, útil para investigación sobre destilación de cadenas de pensamiento en modelos pequeños.
- Evaluación de técnicas de destilación: como caso de estudio reproducible de LoRA en dos fases sobre un modelo base de 1,2B con datasets públicos de trazas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmarks de la model card del modelo base describen al modelo fuente, no a este fine-tune, hasta que una ejecución independiente diga lo contrario. El único dato de evaluación es la pérdida en un conjunto held-out de 201 ejemplos (estratificado por grupo en cinco datasets de la Fase 2, nunca entrenado): 2,699889391884759 antes de la Fase 2 y 1,995967041050114 tras el último guardado, una reducción de 0,7039 nats.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero bf16 ocupa 2340,7 MB, por lo que se necesita aproximadamente 2,5-3 GB de VRAM en bf16 (más overhead de contexto KV); en cuantizaciones de 4 bits (no publicadas) podría bajar a ~1 GB, pero no hay ficheros GGUF disponibles.
- GPU recomendadas: entrenado en Kaggle T4 (16 GB), por lo que una T4 es suficiente para inferencia; también cabe en RTX 3060/4060 (8 GB), RTX 4090, A100 y H100 con holgura.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM en bf16.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub; no se publican ficheros GGUF para llama.cpp/Ollama ni configuración de vLLM/TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liquid.Claude5.Thinking.1B | 1,17B | no disponible (entrenamiento hasta 8192 tokens) | lfm1.0 (umbral 10M USD) | Hugging Face, safetensors bf16 |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | ~1,2B | no disponible | lfm1.0 | Hugging Face |
| Modelos de ~1B con razonamiento (p. ej. familia Qwen3-1.7B) | ~1,7B | no disponible | según modelo | Hugging Face |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base LiquidAI/LFM2.5-1.2B-Thinking, del que este modelo es un fine-tune directo con la misma arquitectura y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al destilar trazas de modelos Claude y datasets comunitarios, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de ~1B; el razonamiento visible no garantiza corrección factual.
- Limitaciones de contexto o idioma: los idiomas no están declarados; el entrenamiento descartó ejemplos de más de 8192 tokens, por lo que el rendimiento más allá de esa longitud no está verificado.
- Restricciones de licencia: LFM Open License v1.0 con uso comercial condicionado a un umbral de ingresos de 10M USD. Además, el dataset `lordx64/agentic-distill-fable-5-sft` es AGPL-3.0 (heredado de Glint-Research/Fable-5-traces) y la model card señala que la licencia de los pesos derivados bajo AGPL es legalmente incierta; este flag es deliberado.
- Algunos datasets de entrenamiento no declaran licencia en su model card (TeichAI/claude-sonnet-4.5-high-reasoning-250x, TeichAI/claude-4.5-opus-high-reasoning-250x, armand0e/claude-opus-4.8-pi-traces, armand0e/Fable-5-Chat), lo que añade incertidumbre legal para uso comercial.
- El modo de razonamiento es permanente: no hay forma de desactivar las etiquetas think, lo que incrementa el coste de tokens en cada generación.
- No se han publicado benchmarks independientes; las métricas del modelo base no son aplicables a este fine-tune.
- El repo se sobrescribe en cada guardado (solo contiene el último checkpoint completo bf16), sin adaptadores ni checkpoints intermedios.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper de referencia (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
- Datasets de entrenamiento (Fase 1): https://huggingface.co/datasets/TeichAI/claude-sonnet-4.5-high-reasoning-250x, https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x, https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x, https://huggingface.co/datasets/TeichAI/Claude-Sonnet-4.6-Reasoning-1100x, https://huggingface.co/datasets/TeichAI/lordx64-claude-opus-4.7-max-cleaned, https://huggingface.co/datasets/armand0e/claude-opus-4.8-pi-traces
- Datasets de entrenamiento (Fase 2): https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces, https://huggingface.co/datasets/lordx64/agentic-distill-fable-5-sft, https://huggingface.co/datasets/armand0e/Fable-5-Chat, https://huggingface.co/datasets/AlinCiocan/fable-5-claude-code-traces, https://huggingface.co/datasets/drkylj/prophet-claude-traces, https://huggingface.co/datasets/atmike/fable-5.1-premium
