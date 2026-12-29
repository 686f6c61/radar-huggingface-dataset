# WithinUsAI/Liquid.GPT6.Thinking.1B

## Resumen

Liquid.GPT6.Thinking.1B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por WithinUsAI. Se trata de un modelo de generación de texto de aproximadamente 1.170 millones de parámetros con arquitectura LFM2 (familia de modelos de Liquid AI), diseñado específicamente para razonamiento permanente con múltiples niveles de esfuerzo ("med", "high", "xhigh", "xhyper"). El modelo resuelve tareas de razonamiento paso a paso, generación de código y resolución de problemas mediante un entrenamiento de destilación supervisada sobre trazas de razonamiento.

Es relevante porque combina un tamaño compacto (1.17B parámetros) con capacidad de razonamiento estructurado permanente y soporte de tool calling, lo que lo hace adecuado para despliegues en hardware limitado. El modelo se entrenó en tres fases con LoRA (r=64, alpha=128, dropout=0.05) sobre el modelo base congelado, con un total de 19.168 ejemplos supervisados y curvas de pérdida documentadas en la model card.

Actualmente el repositorio contiene solo el checkpoint final completo en bf16 (2.340,7 MB) y existe una versión cuantizada Q8_0 en GGUF publicada en un repositorio separado. El modelo fue creado el 18 de diciembre de 2026 y actualizado el 28 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (basada en transformer, según model card del modelo base) |
| Parámetros totales | 1.170.340.608 (~1,17B) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (se mencionan secuencias de hasta 8192 tokens en el entrenamiento) |
| Tipos de cuantización | bf16 en el repo principal; Q8_0 GGUF en repositorio separado; "no disponible" para otras |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (bfloat16), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking y se ajusta mediante LoRA (r=64, alpha=128, dropout=0.05) sobre las capas lineales de atención, convolución y MLP (q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2, w3), con la base congelada en fp16 y usando chunked_sdpa con autocast fp16 en Kaggle T4. El adaptador en fp32 se fusiona en el modelo bf16 completo en cada guardado. El entrenamiento se dividió en tres fases que suman 19.168 ejemplos: Fase 1 (5.270 ejemplos, 330 pasos, datasets de trazas de razonamiento y código), Fase 2 (12.830 ejemplos, 802 pasos, trazas de agentes y depuración, incluyendo AgentInstruct y traysectorias de Kaguki), y Fase 3 (1.068 ejemplos, 67 pasos, calibración en modo "med"). La pérdida held-out final se situó en 0,1588 tras reducirse desde 2,2553 en el modelo final "fix2".

La innovación principal es el "thinking mode" permanente: la plantilla de chat prefija etiquetas think en cada generación y selecciona el nivel de esfuerzo ("med", "high" es el predeterminado, "xhigh", "xhyper") mediante la variable `reasoning_effort`. No existe modo sin razonamiento. Todos los objetivos supervisados se sincronizaron con exactamente un bloque de etiquetas think, usando el razonamiento fuente verbatim cuando existía o vacío cuando no, sin inventar contenido. La Fase 3 entrena en esfuerzo "med" mientras los otros niveles se preservan de las fases 1 y 2. El formato emplea un único BOS y el formato de herramientas de LFM, con 3.383 conjuntos de argumentos JSON parseados y 0 no parseables.

## Capacidades

- Generación de texto conversacional con contexto multi-turno.
- Razonamiento paso a paso permanente con cuatro niveles de esfuerzo (med, high, xhigh, xhyper); no hay modo sin razonamiento.
- Generación y depuración de código, entrenado sobre trazas de coding y debugging (datasets de TeichAI, greghavens, Kazuki).
- Resolución de problemas matemáticos y razonamiento estructurado (datasets FVLabs/tiny-gpt6.2sol-distill-math, FlaneAI).
- Soporte de tool calling y function calling en formato de herramientas de LFM (evidenciado por las trazas de tool calls renderizadas en los datos de entrenamiento).
- Capacidades agénticas y de razonamiento multi-paso (traças de AgentInstruct y trayectorias de agente).
- Capacidades multilingües: no disponibles según los metadatos.
- Capacidad especial: thinking mode permanente con control de esfuerzo mediante plantilla de chat.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas externos, usando el nivel de esfuerzo alto para razonamiento y el modo xhigh cuando se requiere mayor profundidad en la resolución.
- Generación de código en producción: entrenado sobre trazas de depuración y coding, puede integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, con razonamiento visible para trazabilidad.
- Agentes autónomos de resolución de problemas: gracias al soporte de tool calling y razonamiento multi-paso, puede encadenar llamadas a herramientas en tareas de automatización con razonamiento intermedio verificable.
- Asistente de depuración interactiva: el modelo puede analizar trazas de error, proponer hipótesis paso a paso y ejecutar herramientas de inspección de código, aprovechando los datos de debugging de los datasets de entrenamiento.
- Resolución de problemas matemáticos y técnicos: adecuado para aplicaciones educativas o de cálculo asistido donde se requiere mostrar el paso a paso mediante las etiquetas think.
- Prototipado en hardware limitado: con 1,17B parámetros y versión GGUF Q8_0, puede desplegarse en estaciones de trabajo o GPUs de consumo para demos y pruebas de concepto de agentes.
- Generación de trazas de razonamiento para datasets sintéticos: el modelo produce razonamiento estructurado en los cuatro niveles de esfuerzo, útil para generar datos de entrenamiento para modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmark de la model card del modelo base describen al modelo fuente y no a este ajuste fino "hasta que una ejecución independiente de benchmarks diga lo contrario". Los únicos datos de rendimiento disponibles son de pérdida en conjuntos held-out durante el entrenamiento:

| Métrica | Fase 1 | Fase 2 | Fase 3 |
|---|---|---|---|
| Pérdida held-out antes | 1,6476 | 2,3226 | 2,3351 |
| Pérdida held-out después | 1,4406 | 0,6540 | 1,9925 |
| Cambio (nats) | -0,2071 | -1,6686 | -0,3427 |
| Ejemplos entrenados | 5.270 | 12.830 | 1.068 |
| Pasos de optimización | 330 | 802 | 67 |

El modelo final "fix2" reporta held-out de 2,2553 a 0,1588 (según la cabecera de la model card). Estas métricas de pérdida no equivalen a benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en bf16 para los pesos; con overhed de contexto y KV cache, se estima entre 3 y 6 GB según longitud de secuencia (estimación propia basada en el tamaño del checkpoint de 2.340,7 MB).
- GPU recomendadas: el entrenamiento se realizó en Kaggle T4 (16 GB), por lo que una NVIDIA T4 es suficiente para inferencia; también cabe en A100, H100 y RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs consumer con al menos 8 GB de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) usando bf16 o la cuantización Q8_0 GGUF.
- Opciones de despliegue: compatible con endpoints (tag endpoints_compatible); librería transformers; GGUF disponible para llama.cpp, Ollama y otros runners que soporten formato GGUF. vLLM y TGI no confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B | ~1,17B | No disponible | LFM Open License v1.0 (comercial si ingresos < $10M) | Hugging Face (repo principal + GGUF) |
| LiquidAI/LFM2.5-1.2B-Thinking (modelo base) | ~1,2B | No disponible | LFM Open License v1.0 | Hugging Face |
| Alternativas de ~1B con razonamiento (p. ej. Qwen3-1.7B-Thinking) | No disponible en la búsqueda | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de contexto de los modelos alternativos en la información proporcionada. Las únicas relaciones confirmadas son con el modelo base LiquidAI/LFM2.5-1.2B-Thinking, del que este es un ajuste fino derivado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: presente como en todo modelo de lenguaje; el modelo genera bloques de razonamiento que pueden contener errores (la model card advierte que parte de los datos sintéticos de FlaneAI no están verificados independientemente y pueden contener errores de razonamiento).
- Limitaciones de contexto: no se especifica la longitud máxima de contexto en la información; durante el entrenamiento se descartaron ejemplos de más de 8.192 tokens. Se desconoce el contexto efectivo de inferencia.
- Restricciones de licencia: la LFM Open License v1.0 condiciona el uso comercial al umbral de ingresos de 10 millones de dólares; es necesario revisar el archivo LICENSE del repositorio para cumplir con los términos de atribución a Liquid AI.
- El modelo no tiene modo sin razonamiento ("thinking" siempre activo), lo que aumenta el coste de generación y tokens de salida incluso en consultas simples.
- Los niveles de esfuerzo "xhigh" y "xhyper" provienen de fases anteriores y no se recalibraron en la Fase 3.
- Las métricas de pérdida held-out no constituyen evidencia de rendimiento en tareas; no se han publicado benchmarks independientes.
- El repositorio se sobrescribe completamente en cada guardado y contiene únicamente el modelo completo en bf16 (no solo adaptadores), lo que implica un tamaño de repo de 128,7 GB según los metadatos del Hub.
- Uso en producción: validar la calidad de los niveles de esfuerzo y el comportamiento de la plantilla de chat, ya que la generación está condicionada por la variable `reasoning_effort` y un único BOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Versión GGUF Q8_0: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF
- Paper citado en metadatos: https://arxiv.org/abs/2511.23404
- Datasets de entrenamiento (referenciados en el Hub): TeichAI/gpt-5-codex-1000x, TeichAI/gpt-5.1-codex-max-1000x, TeichAI/gpt-5.1-high-reasoning-1000x, Roman1111111/gpt-5.4-step-by-step-reasoning, empero-ai/gpt-5.6-luna-sft-900x, techfren/pelican-astra-trace, greghavens/gpt-5.6-sol-coding-and-debugging-traces, Kazuki1450/pb-traj-astra_6_3_xhigh, Kazuki1450/pb-traj-astra_6_3_high, zai-org/AgentInstruct, Kazuki1450/pb-traj-astra_6_3_medium, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled, FVLabs/tiny-gpt6.2sol-distill-math
