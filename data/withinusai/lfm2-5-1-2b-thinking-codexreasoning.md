# WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning

## Resumen

LFM2.5-1.2B-Thinking.CodexReasoning es un fine-tune del modelo LFM2.5-1.2B-Thinking de Liquid AI, desarrollado por WithinUsAI. Se trata de un modelo de generación de texto de 1.170 millones de parámetros, orientado a razonamiento y generación de código, entrenado mediante LoRA sobre seis datasets sintéticos de destilación procedentes de trazas de modelos de la familia GPT-5/Codex.

El modelo hereda la arquitectura LFM2 de Liquid AI (familia de transformers líquidos) y añade un ajuste fino con LoRA (r=64, alpha=128) sobre las proyecciones de atención, convolución y MLP. El entrenamiento se realizó sobre 1.137.754 tokens de pérdida en 50 pasos de optimizador, con 800 de 5270 ejemplos procesados (1 época parcial), excluyendo ejemplos de más de 8192 tokens.

Su relevancia radica en ser un modelo compacto (1.2B) con modo de razonamiento explícito (bloques de etiquetas think) y capacidad de generación de código, desplegable en hardware modesto. No obstante, el propio autor advierte que no se reclaman mejoras de benchmark y que la evaluación se limita a pérdida en un conjunto held-out.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (familia de Liquid AI; transformer con componentes de convolución/atención híbrida, según modelo base) |
| Parámetros totales | 1.170.340.608 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; los ejemplos de entrenamiento se filtraron a 8192 tokens máximos |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar vía transformers/llama.cpp no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a umbral de ingresos de 10M USD) |
| Formato de pesos | safetensors (bfloat16, 2340.7 MB) |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-1.2B-Thinking de Liquid AI, perteneciente a la familia LFM2 de arquitecturas híbridas con mecanismos de atención y convolución. El fine-tune se aplicó con LoRA de rango 64, alpha 128 y dropout 0.05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2` y `w3`, con la base congelada en fp16 y el adaptador fusionado en el modelo bf16 en cada guardado.

El entrenamiento utilizó seis datasets sintéticos de destilación: `TeichAI/gpt-5-codex-1000x`, `TeichAI/gpt-5.1-codex-max-1000x`, `TeichAI/gpt-5.1-high-reasoning-1000x`, `Roman1111111/gpt-5.4-step-by-step-reasoning`, `empero-ai/gpt-5.6-luna-sft-900x` y `techfren/pelican-astra-trace`. Los ejemplos se renderizaron con el `chat_template.jinja` del modelo, calculando pérdida solo sobre el turno final del asistente y el token `<|im_end|>`. Las trazas de razonamiento se envolvieron en etiquetas think; los ejemplos sin razonamiento fuente llevan un bloque think vacío para no enseñar al modelo a omitir el razonamiento. Se eliminaron duplicados exactos y se descartaron ejemplos de más de 8192 tokens sin truncar. Hiperparámetros: LR pico 0.0001 con decaimiento coseno a 1e-05, warmup de 9 pasos, AdamW (betas 0.9, 0.95), weight decay 0.0, grad clip 1.0, batch efectivo de 16 secuencias, autocast fp16 en Kaggle T4 y gradient checkpointing.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante bloques de etiquetas think.
- Generación y razonamiento sobre código, entrenado con trazas de modelos Codex/GPT-5.
- Modo conversacional con plantilla de chat (`chat_template.jinja`).
- Razonamiento multi-paso (los datos de entrenamiento incluyen trazas de razonamiento de alto nivel).
- Capacidad de seguir instrucciones de sistema (se reemplazó el prompt de identidad de Luna en 890 ejemplos).
- Flujos de agente con llamadas a herramientas: el dataset `pelican-astra-trace` incluye una sesión de agente Codex con convenciones de tool harness (orientada a Blender).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Visión, audio u otras modalidades: no disponible (modelo de solo texto según `pipeline_tag: text-generation`).

## Casos de uso

- Generación de código en pipelines de desarrollo: el modelo puede escribir funciones y scripts (el ejemplo de la model card es una función de primalidad en Python) y su modo de razonamiento permite descomponer tareas de programación antes de emitir código.
- Asistencia a la programación con razonamiento explícito: al producir trazas de razonamiento en etiquetas think, es adecuado para depuración guiada donde se necesita ver el razonamiento intermedio antes de la respuesta final.
- Automatización de tareas de agente con herramientas: el entrenamiento con la sesión `pelican-astra-trace` le dota de convenciones de tool calling y turnos segmentados (prompt + salida de herramienta -> turno del asistente), útil en flujos de agente de un solo dominio.
- Despliegue en hardware de consumo: con 1.17B parámetros y pesos bf16 de ~2.3 GB, puede ejecutarse en GPUs consumer (por ejemplo, T4 de 16 GB usada en el entrenamiento) para prototipado y pruebas locales.
- Destilación de razonamiento en entornos educativos o de investigación: sirve como modelo pequeño para estudiar cómo se transfieren trazas de razonamiento de modelos grandes a modelos compactos.
- Generación de código en entornos con restricciones de recursos: al ser compacto, es candidato para asistentes locales de código donde no se dispone de GPUs de datacenter.
- Evaluación comparativa de fine-tunes: útil como caso de estudio de LoRA sobre modelos líquidos con datasets sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación se limita a pérdida en un conjunto held-out de 200 ejemplos estratificados: pérdida antes de 1.6476 y después de 1.5042 (cambio de -0.1435 nats). El autor señala que las puntuaciones de benchmark de la model card original describen al modelo fuente, no a este fine-tune, hasta que una ejecución independiente diga lo contrario.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2.3 GB en bfloat16 para los pesos; en la práctica, 4-6 GB con overhead de activaciones y contexto para secuencias moderadas.
- GPU recomendadas: NVIDIA T4 (16 GB, usada en el entrenamiento), RTX 3060/4060 o superiores; A100/H100 no son necesarias pero aceleran la inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, T4, etc.).
- Opciones de despliegue: transformers (código de ejemplo en la model card con `AutoModelForCausalLM`, `dtype=torch.bfloat16`, `device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-1.2B-Thinking.CodexReasoning (este) | 1.17B | no disponible (entrenamiento limitado a 8192 tokens) | lfm1.0 (umbral comercial 10M USD) | Hugging Face, 0 descargas, 0 likes |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1.17B | no disponible | lfm1.0 | Hugging Face (modelo fuente) |
| Otros fine-tunes de 1-2B con razonamiento | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los datos de destilación sintética pueden contener errores de razonamiento; el autor no reclama mejoras de benchmark.
- Los ejemplos de más de 8192 tokens se excluyeron, por lo que las trazas de razonamiento muy largas están subrepresentadas.
- La sesión `pelican-astra-trace` enseña un flujo de agente de Blender concreto, incluidas sus convenciones de tool harness, lo que puede sesgar el comportamiento hacia ese dominio.
- El código generado debe ejecutarse y probarse antes de usarse en producción.
- Licencia lfm1.0: el uso comercial está condicionado a un umbral de ingresos de 10M USD; revisar el archivo LICENSE antes de uso comercial.
- El modelo se guardó en el paso 50 con solo 800 de 5270 ejemplos entrenados (época parcial), por lo que el ajuste está incompleto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper referenciado (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- LEAP de Liquid AI: https://leap.liquid.ai/
- Datasets de entrenamiento: https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x, https://huggingface.co/datasets/TeichAI/gpt-5.1-codex-max-1000x, https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x, https://huggingface.co/datasets/Roman1111111/gpt-5.4-step-by-step-reasoning, https://huggingface.co/datasets/empero-ai/gpt-5.6-luna-sft-900x, https://huggingface.co/datasets/techfren/pelican-astra-trace
