# WithinUsAI/Liquid.GPT6.Thinking.1B

## Resumen

Liquid.GPT6.Thinking.1B es un fine-tune de WithinUsAI sobre el modelo base LiquidAI/LFM2.5-1.2B-Thinking de Liquid AI, orientado a mejorar el razonamiento estilo "codex" (trazas de razonamiento largas seguidas de respuesta final) en un modelo de 1.170.340.608 parametros. Se ha entrenado con LoRA (r=64, alpha=128) sobre seis datasets de destilacion sintetica con trazas de razonamiento y sesiones de agente, y el adaptador se ha fusionado en el modelo bf16 completo.

El modelo hereda la arquitectura LFM2 del base (tag `lfm2` en el Hub) y la licencia LFM Open License v1.0, que condiciona el uso comercial a un umbral de ingresos de 10 millones de dolares. Es relevante como ejemplo de destilacion de trazas de razonamiento en modelos pequenos y para evaluar si un fine-tune de 1B puede seguir cadenas de pensamiento estructuradas con etiquetas think y llamadas a herramientas.

El repositorio contiene unicamente el ultimo checkpoint completo en bf16 (model.safetensors, 2340.7 MB, SHA-256 `3627b7dd6695d228f7dbe9c7be91292a278fbbc43e966824776ef207eb2c6c7f`), sin adaptadores ni carpetas de optimizador. El entrenamiento se realizo en una Kaggle T4 con fp16 autocast, 330 pasos de optimizador y 7.610.734 tokens de perdida sobre 5270 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (tag `lfm2` en el Hub; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (limite de entrenamiento; los ejemplos mayores se descartaron) |
| Tipos de cuantizacion | no disponible (el repo solo publica bf16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a umbral de 10M USD de ingresos) |
| Formato de pesos | safetensors (bf16, 2340.7 MB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking, un modelo de la familia LFM2 de Liquid AI. El fine-tune se realizo con LoRA r=64, alpha=128 y dropout=0.05 sobre las proyecciones lineales de atencion, convolucion y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2`, `w3`), con la base congelada en fp16 y el adaptador fusionado en el modelo bf16 completo en cada guardado. Hiperparametros: LR pico 0.0001 con decaimiento a 1e-05, warmup de 9 pasos, coseno sobre 330 pasos planificados, AdamW con betas (0.9, 0.95), weight decay 0.0, grad clip 1.0, batch efectivo de 16 secuencias (micro-batch 1, perdida ponderada por tokens), fp16 autocast en Kaggle T4, gradient checkpointing activado y cross-entropy por trozos calculada solo sobre las posiciones del asistente.

Los datos provienen de seis datasets: TeichAI/gpt-5-codex-1000x (977 usables), TeichAI/gpt-5.1-codex-max-1000x (1000), TeichAI/gpt-5.1-high-reasoning-1000x (1010), Roman1111111/gpt-5.4-step-by-step-reasoning (1500), empero-ai/gpt-5.6-luna-sft-900x (890) y techfren/pelican-astra-trace (93). Cada ejemplo se renderiza con la plantilla de chat del modelo (`chat_template.jinja`) y la perdida se calcula solo sobre el ultimo turno del asistente mas el token de fin. Las trazas de razonamiento se envuelven en etiquetas think seguidas de la respuesta final; las filas sin razonamiento de origen llevan un bloque think vacio para no ensenar al modelo a omitir el razonamiento. Se reemplazo el system prompt de identidad de Luna en 890 ocasiones, se eliminaron duplicados exactos y se descartaron 17 ejemplos de mas de 8192 tokens (nunca se truncaron). La sesion de pelican se segmento en ejemplos por turnos (prompt original + salida previa de herramienta -> turno del asistente o llamada a herramienta) y se omitieron 77 blobs de razonamiento cifrados.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento explicito mediante etiquetas think seguidas de respuesta final.
- Razonamiento paso a paso y trazas largas, destiladas de datasets de modelos tipo codex y high-reasoning.
- Generacion de codigo y resolucion de tareas de programacion, con trazas de razonamiento previas a la respuesta.
- Soporte de llamadas a herramientas y flujo de agente de multiples pasos, aprendido de la sesion de agente pelican (convenciones de un harness de herramientas concreto, orientado a Blender).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.
- Integracion con `transformers` mediante `AutoModelForCausalLM` y `apply_chat_template`.

## Casos de uso

- Asistente de programacion con razonamiento visible: el modelo genera una traza think y despues el codigo; util para depurar prompts de codigo donde interesa inspeccionar el razonamiento intermedio antes de la respuesta.
- Generacion de codigo en pipelines de CI/CD: al soportar llamadas a herramientas y turnos de agente, puede integrarse como paso de generacion de parches o funciones a partir de una especificacion, siempre que el codigo se ejecute y pruebe antes de fusionar.
- Agentes de multiples pasos con herramientas: el entrenamiento con una sesion de agente real (pelican) le da familiaridad con el formato prompt -> llamada a herramienta -> salida -> siguiente turno, adecuado para prototipos de agentes pequenos con presupuesto de VRAM bajo.
- Destilacion y evaluacion de trazas de razonamiento: como modelo de 1.17B con modo think, sirve para estudiar como se comporta un modelo pequeno al imitar trazas de modelos mayores (codex, high-reasoning) en tareas de matematicas y logica.
- Prototipado en entornos con GPU limitada: el checkpoint bf16 ocupa 2340.7 MB, por lo que cabe en GPUs de consumo con cuantizacion posterior (no publicada en el repo) o en bf16 en GPUs de 8 GB o mas.
- Investigacion sobre seguridad de identidad en destilacion: el autor documenta el reemplazo del system prompt de identidad de Luna, lo que lo hace util como caso de estudio de como evitar transferir la identidad del modelo profesor.
- Chat conversacional de proposito general con contexto de hasta 8192 tokens, para tareas de preguntas y respuestas con razonamiento intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las puntuaciones de la model card del modelo base describen al modelo fuente, no a este fine-tune, hasta que se ejecute una evaluacion independiente.

Unica metrica publicada: perdida en un conjunto held-out de 200 ejemplos estratificados de los cinco datasets SFT (nunca entrenados), que baja de 1.6476399754439146 a 1.4405552222295253 (-0.2071 nats). La evolucion por guardado es: paso 50: 1.5042; paso 100: 1.4576; paso 150: 1.4539; paso 200: 1.4491; paso 250: 1.4403; paso 300: 1.4446; final (paso 330): 1.4406.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bf16 pesa 2340.7 MB; en bf16 se necesita aproximadamente 2.5-3 GB de VRAM mas la cache KV para hasta 8192 tokens de contexto. Con cuantizacion a 8 bits o 4 bits (no publicada en el repo) bajaría a rangos de 1.5-2 GB.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 (16 GB) con fp16 autocast y gradient checkpointing; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores. Tambien cabe en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM en bf16/fp16, y en GPUs de 8 GB con contexto largo.
- Opciones de despliegue: `transformers` (metodo documentado por el autor con `AutoModelForCausalLM` y `device_map="auto"`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda `temperature=0.05`, `top_k=50`, `repetition_penalty=1.05` y `max_new_tokens=512` en el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WithinUsAI/Liquid.GPT6.Thinking.1B | 1.170.340.608 | 8192 tokens (entrenamiento) | Sin benchmarks; perdida held-out 1.4406 | lfm1.0 (comercial con umbral de 10M USD) | Hugging Face, safetensors bf16 |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | ~1.2B | no disponible en la informacion proporcionada | Puntuaciones en su model card, no transferibles a este fine-tune | lfm1.0 | Hugging Face |
| Modelos de ~1B con modo thinking de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base LiquidAI/LFM2.5-1.2B-Thinking.

## Limitaciones y advertencias

- Los datos de destilacion sintetica pueden contener errores de razonamiento; el autor no reclama mejoras en benchmarks.
- Los ejemplos de mas de 8192 tokens se excluyeron del entrenamiento, por lo que las trazas muy largas estan infrarrepresentadas y el contexto efectivo esta limitado a 8192 tokens.
- La sesion de pelican ensena un unico flujo de agente con Blender y las convenciones de su harness de herramientas; puede inducir ese formato en otros contextos de agente.
- El codigo generado debe ejecutarse y probarse antes de usarse en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un fine-tune sobre datos sinteticos de razonamiento, el riesgo es relevante en tareas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no hay garantia de comportamiento multilingue.
- Restricciones de licencia: LFM Open License v1.0, con uso comercial condicionado al umbral de 10 millones de dolares de ingresos; revisar `LICENSE` antes de uso comercial.
- El conjunto held-out de 200 ejemplos no incluye ejemplos de pelican (solo entrenamiento), por lo que la evaluacion no cubre ese dominio.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un fine-tune reciente sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper referenciado en tags: arxiv:2511.23404 (https://arxiv.org/abs/2511.23404)
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x
  - https://huggingface.co/datasets/TeichAI/gpt-5.1-codex-max-1000x
  - https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x
  - https://huggingface.co/datasets/Roman1111111/gpt-5.4-step-by-step-reasoning
  - https://huggingface.co/datasets/empero-ai/gpt-5.6-luna-sft-900x
  - https://huggingface.co/datasets/techfren/pelican-astra-trace
