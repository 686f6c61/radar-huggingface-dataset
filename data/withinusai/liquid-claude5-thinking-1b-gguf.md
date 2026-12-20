# WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF

## Resumen

Liquid.Claude5.Thinking.1B-GGUF es la cuantización Q8_0 en formato GGUF del modelo WithinUsAI/Liquid.Claude5.Thinking.1B, un ajuste fino en dos fases del modelo LiquidAI/LFM2.5-1.2B-Thinking de Liquid AI. El modelo base emplea la arquitectura `lfm2` (Lfm2ForCausalLM), una arquitectura híbrida de 16 capas que combina 10 capas de convolución corta con 6 capas de atención completa, con un tamaño de pesos completo de 1.170.340.608 parámetros.

El objetivo del modelo es el razonamiento de tipo "thinking" permanente: el modo de razonamiento está siempre activado y no puede desactivarse, con cuatro niveles de esfuerzo (`med`, `high`, `xhigh`, `xhyper`) seleccionables mediante el argumento `reasoning_effort` de la plantilla de chat. El ajuste se realizó sobre 12 conjuntos de datos de trazas de razonamiento y código, con 10.708 ejemplos entrenados en la fase 2 y 670 pasos de optimizador.

Es relevante para desarrolladores que necesitan un modelo pequeño (1,17B parámetros) con razonamiento explícito y despliegue en local mediante llama.cpp u otros runtimes GGUF que implementen la arquitectura `lfm2`. Su licencia LFM Open License v1.0 permite uso comercial condicionado a un umbral de ingresos anuales de 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (Lfm2ForCausalLM): 16 capas (10 short-conv + 6 full-attention), hidden 2048, vocab 65536, embedding atado |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (pesos 2D en Q8_0; normas y tensores pequeños en F32) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a umbral de 10M USD de ingresos anuales) |
| Formato de pesos | GGUF (archivo `Liquid.Claude5.Thinking.1B-Q8_0.gguf`, 1.246.259.456 bytes) |
| Tensor count | 148 tensores (55 F32, 93 Q8_0) |
| Tokenizer | longitud 64402, BOS 1 / EOS 7 / PAD 0 |
| Modelo base | LiquidAI/LFM2.5-1.2B-Thinking (vía WithinUsAI/Liquid.Claude5.Thinking.1B) |
| Repo size | 1.2 GB |

## Arquitectura y entrenamiento

La arquitectura `lfm2` (Lfm2ForCausalLM) es un transformer híbrido de 16 capas: 10 capas de convolución corta y 6 capas de atención completa, con dimensión oculta de 2048, vocabulario de 65536 y embedding atado. La cuantización Q8_0 se generó con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp a partir del checkpoint bf16 final de la fase 2 (commit `eee1234dfc47b2ef571d679bfb3a87807a5bd168`, SHA-256 del `model.safetensors` bf16 `cd0895d3fe57bcccf8ef166bef463ee87e4c5d31fd5bfc0c544dc83c690a7e59`).

El ajuste fino se realizó en dos fases sobre 12 conjuntos de datos de trazas de razonamiento y código (TeichAI/claude-sonnet-4.5-high-reasoning-250x, TeichAI/claude-4.5-opus-high-reasoning-250x, TeichAI/Claude-Opus-4.6-Reasoning-887x, TeichAI/Claude-Sonnet-4.6-Reasoning-1100x, TeichAI/lordx64-claude-opus-4.7-max-cleaned, armand0e/claude-opus-4.8-pi-traces, greghavens/fable-5-coding-and-debugging-traces, lordx64/agentic-distill-fable-5-sft, armand0e/Fable-5-Chat, AlinCiocan/fable-5-claude-code-traces, drkylj/prophet-claude-traces y atmike/fable-5.1-premium). La fase 2 entrenó 10.708 ejemplos en 670 pasos de optimizador, con 2.742.808 tokens acumulados de pérdida. La pérdida held-out de la fase 2 pasó de 2,699889391884759 a 1,995967041050114. No se documenta el uso de RLHF o DPO.

La innovación destacable es el modo de razonamiento permanente con etiquetas think: la plantilla de chat inyecta siempre la instrucción de pensamiento y el prompt de generación abre siempre con la etiqueta think. El nivel de profundidad se controla con el argumento `reasoning_effort` (`med`, `high` por defecto, `xhigh`, `xhyper`); los valores inválidos, incluido `"off"`, lanzan un error por diseño.

## Capacidades

- Generación de texto conversacional y razonamiento explícito con etiquetas think siempre activadas.
- Cuatro niveles de esfuerzo de razonamiento: `med` (breve y directo), `high` (por defecto, paso a paso con verificación de resultado), `xhigh` (alternativas exhaustivas, casos límite, autocrítica) y `xhyper` (pensamiento multipasada de máxima profundidad).
- Generación de código y depuración, según los conjuntos de datos de trazas de codificación empleados en el ajuste.
- Razonamiento agéntico y multi-paso, según los conjuntos de datos de trazas de agentes empleados.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidades multilingües: no disponible (idiomas no disponibles).
- Capacidades de visión o audio: no disponible (modelo de texto).

## Casos de uso

- Razonamiento local en equipos con recursos limitados: con 1,17B parámetros y cuantización Q8_0 (1,2 GB en disco), el modelo puede ejecutarse en CPU o GPU de gama media con llama.cpp, adecuado para prototipos de razonamiento sin depender de la nube.
- Generación de código asistida en local: el ajuste incluye trazas de codificación y depuración, por lo que puede integrarse en editores o pipelines de CI/CD mediante llama.cpp para sugerencias y explicaciones de código.
- Agentes de razonamiento multi-paso: los conjuntos de datos de trazas agénticas permiten usar el modelo en flujos de varios pasos con razonamiento explícito visible en las etiquetas think.
- Análisis con profundidad de razonamiento configurable: el argumento `reasoning_effort` permite ajustar el coste computacional según la tarea (`med` para respuestas rápidas, `xhigh` o `xhyper` para problemas complejos).
- Evaluación de técnicas de ajuste fino y destilación: el modelo documenta pérdida held-out por fase y 12 conjuntos de datos, útil como referencia para investigar ajuste fino de modelos pequeños con trazas de razonamiento.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con GGUF, los datos no salen del equipo, adecuado para entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se realiza ninguna afirmación de benchmark para este modelo ni para esta cuantización; solo se documenta la pérdida held-out de la fase 2 (de 2,699889391884759 a 1,995967041050114).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos Q8_0, más overhead de contexto y KV cache (no documentado).
- GPU recomendadas: no disponible (la model card no especifica GPU; el modelo es de 1,17B parámetros y cabe en GPUs consumer).
- Cabe en GPU consumer: sí, por tamaño (1,2 GB de pesos Q8_0), en cualquier GPU con al menos ~2 GB de VRAM libre; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (requiere una build con soporte de arquitectura `lfm2`; las builds antiguas sin soporte `lfm2` rechazan la carga), u otro runtime GGUF que implemente `lfm2`. No se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible (la model card indica que la carga y generación en una build concreta de runtime no se benchmarkeó para esta cuantización).
- Nota de runtime: se recomienda configurar un límite de tokens máximo y cadenas de parada en el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF | 1,17B | no disponible | lfm1.0 | GGUF Q8_0 | Cuantización Q8_0 del ajuste fino con thinking permanente |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B (según nombre) | no disponible | LFM Open License v1.0 (según model card) | no disponible | Modelo base del ajuste fino |
| WithinUsAI/Liquid.Claude5.Thinking.1B | 1,17B | no disponible | lfm1.0 | safetensors bf16 | Repo fuente bf16 del que deriva esta cuantización |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El razonamiento está permanentemente activado: no existe modo "off" y el valor `"off"` lanza un error por diseño en la plantilla. Esto incrementa el coste de tokens en todas las generaciones.
- Riesgo de alucinación: no se documenta evaluación de fiabilidad; el modelo no aporta benchmarks que permitan estimar la tasa de alucinación.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible; no se documenta la ventana de contexto máxima.
- Restricciones de licencia: LFM Open License v1.0 con atribución retenida y uso comercial condicionado a un umbral de ingresos anuales de 10 millones de dólares.
- Licencias de los conjuntos de datos: las licencias de los datasets de origen se mantienen; en particular, `lordx64/agentic-distill-fable-5-sft` es AGPL-3.0, lo que puede afectar a la redistribución o uso comercial.
- Compatibilidad de runtime: requiere una build de llama.cpp (u otro runtime GGUF) con soporte de arquitectura `lfm2`; las builds sin soporte rechazan la carga del archivo.
- La carga y generación en una build concreta de runtime no se benchmarkeó para esta cuantización; el autor recomienda configuración conservadora (límite de tokens y cadenas de parada).
- No se han publicado resultados de benchmarks; no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF
- Modelo base del ajuste (bf16): https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset TeichAI/claude-sonnet-4.5-high-reasoning-250x: https://huggingface.co/datasets/TeichAI/claude-sonnet-4.5-high-reasoning-250x
- Dataset TeichAI/claude-4.5-opus-high-reasoning-250x: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset TeichAI/Claude-Opus-4.6-Reasoning-887x: https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x
- Dataset TeichAI/Claude-Sonnet-4.6-Reasoning-1100x: https://huggingface.co/datasets/TeichAI/Claude-Sonnet-4.6-Reasoning-1100x
- Dataset TeichAI/lordx64-claude-opus-4.7-max-cleaned: https://huggingface.co/datasets/TeichAI/lordx64-claude-opus-4.7-max-cleaned
- Dataset armand0e/claude-opus-4.8-pi-traces: https://huggingface.co/datasets/armand0e/claude-opus-4.8-pi-traces
- Dataset greghavens/fable-5-coding-and-debugging-traces: https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
- Dataset lordx64/agentic-distill-fable-5-sft: https://huggingface.co/datasets/lordx64/agentic-distill-fable-5-sft
- Dataset armand0e/Fable-5-Chat: https://huggingface.co/datasets/armand0e/Fable-5-Chat
- Dataset AlinCiocan/fable-5-claude-code-traces: https://huggingface.co/datasets/AlinCiocan/fable-5-claude-code-traces
- Dataset drkylj/prophet-claude-traces: https://huggingface.co/datasets/drkylj/prophet-claude-traces
- Dataset atmike/fable-5.1-premium: https://huggingface.co/datasets/atmike/fable-5.1-premium
- Script de conversión/publicación: `LiquidClaude5_GGUF_Publish_Kaggle_Cell.py` (incluido en el repo)
- Plantilla de chat: `chat_template.jinja` (incluida en el repo)
