# WithinUsAI/Liquid.GPT6.Thinking.1B

## Resumen

Liquid.GPT6.Thinking.1B es un fine-tune de tercera fase del modelo LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por WithinUsAI sobre la arquitectura LFM2 de Liquid AI. Con 1.170.340.608 parámetros en pesos completos (aproximadamente 1,17B), el modelo se presenta como un ajuste orientado a razonamiento permanente ("thinking" siempre activo) y a la destilación de trazas de razonamiento procedentes de múltiples datasets de tipo GPT-5/6, código, depuración y matemáticas.

El modelo parte de LFM2.5-1.2B-Thinking y ha sido entrenado en tres fases mediante LoRA (r=64, alpha=128, dropout=0,05) sobre las proyecciones de atención, convolución y MLP, con la base congelada en fp16 y el adaptador en fp32, fusionado en un modelo bf16 completo en cada guardado. La tercera fase, la más reciente, se entrenó a esfuerzo de razonamiento "med" con 67 pasos de optimizador, 118.185 tokens de pérdida y 1.068 ejemplos (una época).

Su relevancia radica en ser un ejemplo de destilación de razonamiento en un modelo pequeño (1,2B) con modos de esfuerzo configurables ("med", "high", "xhigh", "xhyper") y sin modo "off", lo que lo hace interesante para despliegues con recursos limitados que requieren trazas de pensamiento explícitas. La licencia LFM Open License v1.0 condiciona el uso comercial a un umbral de ingresos de 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer híbrido con capas de convolución, según arquitectura base LFM2.5-1.2B-Thinking) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (los ejemplos de entrenamiento superiores a 8192 tokens se descartaron, nunca truncados) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a umbral de 10M USD de ingresos) |
| Formato de pesos | safetensors (bfloat16, 2340,7 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 de Liquid AI, que combina capas de atención con capas de convolución (el tag del Hub indica "lfm2"). El fine-tune se realizó en tres fases mediante LoRA con rango 64, alpha 128 y dropout 0,05 aplicado a las proyecciones lineales 'q_proj', 'k_proj', 'v_proj', 'out_proj', 'in_proj', 'w1', 'w2' y 'w3'. La base se mantuvo congelada en fp16 y el adaptador en fp32, fusionándose en bf16 completo en cada guardado. El entrenamiento se ejecutó en Kaggle T4 con chunked_sdpa y autocast fp16.

La Fase 1 (330 pasos, 7.610.734 tokens de pérdida, 5.270 ejemplos) usó datasets de código y razonamiento de TeichAI, Roman1111111, empero-ai y techfren. La Fase 2 (802 pasos, 801.475 tokens de pérdida, 12.830 ejemplos) incorporó trazas de código y depuración, trayectorias de agente y AgentInstruct. La Fase 3 (67 pasos, 118.185 tokens de pérdida, 1.068 ejemplos) añadió trayectorias de código de Kazuki (esfuerzo medium), problemas de FlaneAI (GPL-2.0) y destilación matemática de FVLabs.

Una innovación destacable es el "thinking permanente": el chat template prellena la etiqueta think en cada generación y selecciona el esfuerzo mediante la variable `reasoning_effort` con valores `med`, `high` (por defecto), `xhigh` y `xhyper`, sin modo desactivado. Todos los objetivos supervisados se sincronizaron con exactamente un bloque think; se auditó que 1.876 objetivos cumplieran la regla (0 violaciones), con 227 razonamientos reales preservados y 1.649 envueltos en think vacío. La pérdida se calcula solo sobre el turno final del asistente y el token de fin, con 58.636 tokens de razonamiento supervisados con pérdida activada.

## Capacidades

- Generación de texto conversacional con razonamiento explícito permanente (bloques think obligatorios).
- Modos de esfuerzo de razonamiento configurables: `med`, `high`, `xhigh`, `xhyper`.
- Generación de código y depuración (entrenado con trazas de código de TeichAI, greghavens y Kazuki).
- Resolución de problemas matemáticos paso a paso (destilación de FVLabs).
- Soporte de tool calling / function calling en formato LFM (3.383 conjuntos de argumentos JSON parseados en la Fase 3).
- Razonamiento multi-paso y trayectorias de agente (AgentInstruct, trayectorias de Kazuki).
- Capacidades multilingües: no disponible.

## Casos de uso

- **Generación de código en producción**: el modelo puede integrarse en pipelines de CI/CD para generar parches y tests, aprovechando su entrenamiento en trazas de código y depuración y su soporte de tool calling en formato LFM.
- **Agentes de razonamiento multi-paso**: con modos `high` o `xhigh` y tool calling, puede encadenar llamadas a herramientas para tareas de resolución de problemas, aunque su ventana de 8192 tokens limita la longitud de las trayectorias.
- **Asistente de depuración**: entrenado con trazas de depuración (greghavens), puede analizar errores y proponer correcciones paso a paso con razonamiento visible.
- **Tutor matemático**: la destilación matemática de FVLabs permite resolver problemas con pasos numerados y verificación explícita dentro del bloque think.
- **Prototipado de razonamiento en recursos limitados**: con 1,17B parámetros y pesos bf16 de 2,3 GB, cabe en GPUs de consumo (por ejemplo, RTX 4090) para experimentación con modos de esfuerzo.
- **Evaluación de destilación de razonamiento**: útil para investigadores que estudian cómo se transfieren trazas de razonamiento de modelos grandes a modelos pequeños mediante LoRA y think-sync.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmarks de la tarjeta del modelo fuente describen al modelo original, no a este fine-tune, hasta que una ejecución independiente diga lo contrario. El único dato de evaluación es la pérdida en held-out (99 ejemplos, group-aware): 2,3351 antes de la Fase 3 y 1,9925 después (cambio de -0,3427 nats).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3-2,5 GB en bf16; en cuantización de 8 bits rondaría 1,2-1,5 GB y en 4 bits alrededor de 0,8-1 GB (estimaciones según el tamaño de parámetros; no hay datos oficiales de cuantización).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el entrenamiento se realizó en Kaggle T4.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (biblioteca indicada en el Hub); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque el formato safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B | 1,17B | 8192 tokens | lfm1.0 (umbral 10M USD) | Hugging Face (WithinUsAI) |
| LiquidAI/LFM2.5-1.2B-Thinking | aproximadamente 1,2B | no disponible | lfm1.0 | Hugging Face (LiquidAI) |
| Modelos de 1-2B con razonamiento (por ejemplo, Qwen2.5-1.5B-Instruct) | 1,5B | no disponible en esta ficha | Apache 2.0 (según modelo) | Hugging Face |

La comparativa se limita al modelo base y a alternativas genéricas de tamaño similar; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; los datasets de entrenamiento incluyen datos sintéticos (FlaneAI advierte de posibles errores de razonamiento no verificados independientemente).
- Riesgo de alucinación: presente, como en todo modelo generativo; la model card no cuantifica este riesgo.
- Limitaciones de contexto: ventana de 8192 tokens; los ejemplos más largos se descartaron en entrenamiento, lo que puede degradar el rendimiento en contextos extensos.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se basa en datasets mayoritariamente en inglés.
- Restricciones de licencia: LFM Open License v1.0 condiciona el uso comercial al umbral de 10 millones de dólares de ingresos; se preserva la atribución a Liquid AI.
- Caveat de producción: el modo think es permanente (no hay modo "off"), lo que incrementa el coste de tokens de salida; la evaluación held-out es solo de pérdida y no constituye una afirmación de benchmark; el repo se sobrescribe en cada guardado (solo contiene el último checkpoint completo bf16).

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper de referencia (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
- Licencia LFM Open License v1.0: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B/blob/main/LICENSE
