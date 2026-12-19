# WithinUsAI/Liquid.Claude5.Thinking.1B

## Resumen

Liquid.Claude5.Thinking.1B es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el modelo base LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por el usuario WithinUsAI. El modelo hereda la arquitectura LFM2 de Liquid AI (1.170.340.608 parametros) y se ha especializado mediante destilacion de trazas de razonamiento y de agente procedentes de seis conjuntos de datos etiquetados como "Claude" (TeichAI y armand0e), con el objetivo de reproducir patrones de razonamiento extendido y uso de herramientas en un modelo de ~1,2B parametros.

La caracteristica diferencial es su modo de "pensamiento permanente": la plantilla de chat antepone una etiqueta think en cada generacion y no existe modo desactivado. El nivel de esfuerzo se selecciona mediante la variable `reasoning_effort` con cuatro valores (`med`, `high` por defecto, `xhigh`, `xhyper`), aunque la Fase 1 solo entrena `high` y `xhyper`. El checkpoint publicado corresponde al paso 100 de la Fase 1, con 1.600 ejemplos entrenados de 7.149 y una perdida en held-out que baja de 1,6969 a 1,4334 nats.

Es relevante ahora porque demuestra una via de bajo coste (entrenamiento en una unica Kaggle T4) para dotar a un modelo pequeno de patrones de razonamiento estructurado y llamadas a herramientas, aunque su licencia y su estado de entrenamiento parcial exigen cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer hibrido de Liquid AI, segun el modelo base) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de mas de 8192 tokens se descartaron durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a un umbral de ingresos de 10 millones de dolares) |
| Formato de pesos | safetensors (bfloat16, 2340,7 MB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking, un modelo de ~1,17B parametros de la familia LFM2 de Liquid AI. El ajuste se realizo con LoRA de rango 64, alpha 128 y dropout 0,05 aplicado a las proyecciones lineales de atencion, convolucion y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2`, `w3`), con la base congelada en fp16 y el adaptador en fp32, fusionado en el modelo bf16 completo en cada guardado. El entrenamiento se ejecuto en una Kaggle T4 con autocast fp16, gradient checkpointing y atencion SDPA por bloques (chunked_sdpa).

Los datos provienen de seis conjuntos: `TeichAI/claude-sonnet-4.5-high-reasoning-250x`, `TeichAI/claude-4.5-opus-high-reasoning-250x`, `TeichAI/Claude-Opus-4.6-Reasoning-887x`, `TeichAI/Claude-Sonnet-4.6-Reasoning-1100x`, `TeichAI/lordx64-claude-opus-4.7-max-cleaned` y `armand0e/claude-opus-4.8-pi-traces`. De 7.470 objetivos supervisados auditados, 7.234 conservan razonamiento real y 237 se envolvieron con un bloque think vacio; los ejemplos de mas de 8192 tokens se descartaron completos (121 en total) y los duplicados exactos se eliminaron globalmente. La perdida se calcula solo sobre el turno final del asistente mas el token de fin, incluyendo los tokens de razonamiento dentro del bloque think (2.030.297 tokens de pensamiento supervisados). Hiperparametros: LR pico 1e-4 con suelo 1e-5, warmup de 13 pasos, coseno sobre 447 pasos planificados, AdamW (0,9; 0,95), weight decay 0,0, grad clip 1,0 y batch efectivo de 16 secuencias.

## Capacidades

- Generacion de texto conversacional en un solo turno supervisado, con razonamiento extendido obligatorio (etiquetas think presentes en cada generacion).
- Seleccion de esfuerzo de razonamiento mediante la variable `reasoning_effort` (`med`, `high`, `xhigh`, `xhyper`), aunque solo `high` y `xhyper` se entrenaron en la Fase 1.
- Llamadas a herramientas (tool calling) en formato de herramienta de LFM, aprendidas de las trazas de agente de `armand0e/claude-opus-4.8-pi-traces`.
- Razonamiento multi-paso y trazas de agente procedentes de sesiones de harness "pi" (4 sesiones, solo entrenamiento).
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado en el Hub).
- Modo de pensamiento desactivable: no existe; el pensamiento esta siempre activo.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Razonamiento estructurado en tareas de matematicas y logica: el modelo produce cadenas de pensamiento explicitas en cada generacion, lo que facilita auditar el proceso de resolucion en entornos educativos o de evaluacion interna.
- Agentes con uso de herramientas en flujos acotados: al haberse entrenado con llamadas a herramientas en formato LFM, puede integrarse en pipelines de agentes que requieran invocar funciones con contexto corto y bajo coste de inferencia.
- Prototipado de asistentes conversacionales en hardware modesto: con 1,17B parametros y pesos bf16 de 2,3 GB, cabe en GPUs de consumo para pruebas de concepto de atencion al cliente o asistentes internos.
- Generacion de trazas de razonamiento para destilacion: util como generador de datos sinteticos de cadenas de pensamiento para entrenar modelos mayores o para aumentar datasets de razonamiento.
- Evaluacion de tecnicas de ajuste fino de bajo coste: sirve como referencia reproducible de un pipeline LoRA fusionado entrenado en una T4 con registro detallado de hiperparametros y auditoria de datos.
- Investigacion sobre control de esfuerzo de razonamiento: permite estudiar el efecto de las variables `reasoning_effort` en la longitud y calidad del bloque think, aunque `med` y `xhigh` no estan entrenados.
- Clasificacion y extraccion de informacion con justificacion: el bloque think obligatorio permite obtener una explicacion del razonamiento antes de la respuesta final en tareas de analisis de documentos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una evaluacion de perdida en held-out (200 ejemplos estratificados, nunca entrenados): 1,6969 nats antes de la Fase 1 y 1,4334 nats tras el ultimo guardado (cambio de -0,2635 nats). La propia model card advierte de que las puntuaciones de benchmark de la model card del modelo base describen al modelo fuente, no a este fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5-3 GB para los pesos (2,34 GB) mas la cache KV y overhead del runtime; en cuantizacion de 4 bits (no publicada por el autor, pero aplicable con herramientas estandar) cabria por debajo de 1,5 GB.
- GPU recomendadas: el propio autor entreno en una Kaggle T4 (16 GB), suficiente para inferencia y para el ajuste LoRA; tambien cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM en bf16 y en GPUs integradas o CPU mediante cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en el Hub), con compatibilidad de endpoints; no se declara soporte explicito para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo transformers con safetensors deberia poder convertirse a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| WithinUsAI/Liquid.Claude5.Thinking.1B | 1,17B | no disponible | lfm1.0 | Fine-tune Fase 1, 100 pasos |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | no disponible | lfm1.0 | Modelo base oficial |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Modelo oficial |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Modelo oficial |

Frente al modelo base, este fine-tune anade pensamiento permanente y datos de trazas de agente, pero su entrenamiento esta incompleto (1.600 de 7.149 ejemplos) y no hay benchmarks independientes. Frente a alternativas como Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct, la licencia lfm1.0 es mas restrictiva para uso comercial y el soporte multilingue no esta declarado.

## Limitaciones y advertencias

- Entrenamiento parcial: el checkpoint corresponde al paso 100 de la Fase 1 (1.600 de 7.149 ejemplos, 1 epoca), por lo que el modelo no ha visto la totalidad de los datos.
- Sin benchmarks independientes: las unicas metricas publicadas son de perdida en held-out; no hay evidencia de rendimiento en tareas reales.
- Pensamiento siempre activo: no existe modo desactivado, lo que incrementa la latencia y el consumo de tokens en todas las generaciones.
- Modos de esfuerzo no entrenados: `med` y `xhigh` existen en la plantilla pero la Fase 1 no los entrena, por lo que su comportamiento es impredecible.
- Riesgo de alucinacion: al ser un modelo de 1,17B parametros con destilacion de trazas de modelos mayores, puede reproducir razonamientos plausibles pero incorrectos; no se ha medido la tasa de alucinacion.
- Licencia restrictiva: LFM Open License v1.0 condiciona el uso comercial a un umbral de ingresos de 10 millones de dolares; hay que revisar el archivo LICENSE antes de desplegar en produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; se asume predominantemente ingles por los datasets de origen.
- Datos de origen con licencias dispares: dos datasets no declaran licencia en su model card, lo que anade incertidumbre legal sobre la redistribucion.
- Contexto limitado en entrenamiento: los ejemplos de mas de 8192 tokens se descartaron, por lo que el modelo no se ha entrenado con contextos largos.
- Identidad: la model card declara que no se ensena otra identidad distinta a la del modelo, pero el nombre "Claude5" puede inducir a confusion sobre su origen.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset TeichAI/claude-sonnet-4.5-high-reasoning-250x: https://huggingface.co/datasets/TeichAI/claude-sonnet-4.5-high-reasoning-250x
- Dataset TeichAI/claude-4.5-opus-high-reasoning-250x: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset TeichAI/Claude-Opus-4.6-Reasoning-887x: https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x
- Dataset TeichAI/Claude-Sonnet-4.6-Reasoning-1100x: https://huggingface.co/datasets/TeichAI/Claude-Sonnet-4.6-Reasoning-1100x
- Dataset TeichAI/lordx64-claude-opus-4.7-max-cleaned: https://huggingface.co/datasets/TeichAI/lordx64-claude-opus-4.7-max-cleaned
- Dataset armand0e/claude-opus-4.8-pi-traces: https://huggingface.co/datasets/armand0e/claude-opus-4.8-pi-traces
- Paper referenciado en tags (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
