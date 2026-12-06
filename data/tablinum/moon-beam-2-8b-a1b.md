# tablinum/Moon-Beam-2-8B-A1B

## Resumen

Moon-Beam 2 · 8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con bucle interno, desarrollado por tablinum. Cuenta con 7.893.392.800 parámetros totales y aproximadamente 1B activos por token, y está entrenado para una ventana de contexto de 3.145.728 tokens (3M) mediante extensión YaRN ×24. Su arquitectura se construye sobre el tronco BailingMoeV3, al que se añade una banda de capas intermedias (12-19) que se ejecutan dos veces por token, con mecanismos de condicionamiento por pasada.

El modelo resuelve el problema del razonamiento y la recuperación de información en conversaciones extremadamente largas. Según la model card, con la evidencia relevante proporcionada directamente en el prompt, responde correctamente al 99% de las tareas de conversación larga hasta 3M tokens, y mantiene un 100% de recall a 2,9M tokens. La tesis central del autor es que la memoria de trabajo pertenece al arnés (harness) y no solo al modelo: Moon-Beam 2 solo acierta el 8% de las tareas sin ayuda, el 77% con extractos del ledger de sesión de terrabeam y el 99% cuando se le entrega la evidencia directamente.

Es relevante ahora porque combina tres tendencias técnicas: arquitecturas MoE con atención híbrida (MLA + KDA), capas recurrentes o "looped" para aumentar la profundidad efectiva sin aumentar parámetros, y ventanas de contexto de millones de tokens con decodificación práctica. Se distribuye con licencia MIT, pesos en BF16 y builds GGUF, lo que facilita su evaluación e integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 con banda de capas en bucle (looped MoE); atención híbrida MLA + KDA |
| Parametros totales | 7.893.392.800 (aprox. 8B) |
| Parametros activos | Aproximadamente 1B por token (MoE, top-8 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 3.145.728 tokens (3M), con YaRN ×24 sobre las dimensiones RoPE de MLA |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF hasta "Lite-Beam" de 2,07 GB; NVFP4; MLX 4-bit y 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) + loop.json y loop.safetensors; builds GGUF, NVFP4 y MLX |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres segmentos: un preludio de capas L0-L11, una banda en bucle L12-L19 que se ejecuta dos veces por token, y una coda L20-L23. El condicionamiento por pasada incluye un embedding aprendido por pasada, un adaptador de reentrada pequeño (RMSNorm → 1536→256 → SiLU → 256→1536) y una reinvención de la entrada antes de la segunda pasada. La segunda pasada dispone de sus propios routers y de cachés KV y estado KDA independientes. La atención combina 6 capas MLA (caché creciente) con 18 capas KDA (estado de tamaño fijo), lo que reduce el coste de memoria en contextos largos. Los expertos son 128 enrutados con top-8 y agrupación limitada 8×4, más un experto compartido, con routers en fp32 y sesgo de balanceo de carga.

El entrenamiento parte del modelo base tablinum/Moon-Beam-8B-A1B mediante fine-tuning, e incluye una etapa específica de contexto largo que extiende la ventana hasta 3M tokens. La model card indica que el razonamiento en contexto corto no se degrada tras esta etapa: GSM8K pasa de 95,45% / 95,38% (antes del contexto largo) a 95,15% / 94,84% (después, con bucle desactivado y activado respectivamente). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO. La implementación de referencia de inferencia con bucle es loop_infer.py, que carga pesos y loop con la precisión de entrenamiento y genera de forma voraz con cachés por pasada.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 3M tokens.
- Razonamiento aritmético y de sentido común en contexto corto (GSM8K ~95%).
- Recuperación de información ("needle in a haystack") a escala de millones de tokens: 100% de recall a 2,9M tokens según la model card.
- Razonamiento de múltiples pasos mediante la banda en bucle, que aporta profundidad efectiva adicional.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones con roles.
- Capacidad de operar con evidencia inyectada por el arnés (session ledger de terrabeam) para tareas de conversación larga.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo "thinking" explícito en la información disponible.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Análisis de conversaciones de negocio de muy larga duración: con 3M tokens de contexto, el modelo puede procesar un historial completo de atención al cliente o de ventas y responder preguntas sobre cualquier punto del mismo, siempre que el arnés le entregue los extractos relevantes.
- Auditoría y cumplimiento documental: ingerir contratos, correos y actas extensas en un único prompt y extraer cláusulas, obligaciones o inconsistencias, aprovechando el recall alto a escalas de millones de tokens.
- Asistentes de investigación con memoria de sesión: integrar el modelo con un ledger de sesión (como terrabeam) que seleccione evidencias y las inyecte en el prompt, logrando el 99% de acierto en tareas de conversación larga reportado por el autor.
- Búsqueda aumentada sobre corpus masivos: usar el modelo como lector de evidencia en un pipeline RAG donde el recuperador externo selecciona pasajes y el modelo razona sobre ellos en un contexto de hasta 3M tokens.
- Despliegue en hardware de consumo: con los builds GGUF (hasta 2,07 GB en la variante Lite-Beam) y el runtime mbloop-b2 de llama.cpp, es viable ejecutar el modelo en equipos con GPU consumer o incluso CPU para prototipos.
- Evaluación de arquitecturas MoE con bucle: servir como referencia para investigadores que quieran estudiar el efecto de capas recurrentes y condicionamiento por pasada en tareas de contexto largo.
- Generación de resúmenes de hilos de soporte técnico: procesar tickets y conversaciones acumuladas y producir resúmenes estructurados con trazabilidad a la evidencia citada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| GSM8K (bucle desactivado) | 95,15% | Tras etapa de contexto largo |
| GSM8K (bucle activado) | 94,84% | Tras etapa de contexto largo |
| GSM8K (bucle desactivado, antes) | 95,45% | Antes de etapa de contexto largo |
| GSM8K (bucle activado, antes) | 95,38% | Antes de etapa de contexto largo |
| Staircase, sin ayuda | 8% de tareas | Conversación de 8K a 3M tokens |
| Staircase, con ledger de terrabeam | 77% de tareas | Conversación de 8K a 3M tokens |
| Staircase, con evidencia directa | 99% de tareas | Conversación de 8K a 3M tokens |
| Recall a 2,9M tokens | 100% | Tarea de recuperación |
| Nuevos tokens por seguimiento | Máximo 313 | Respuestas de seguimiento |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. Las tablas completas se remiten a la model card del build GGUF.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,8 GB solo para pesos, más cachés KV/KDA y activaciones; en la práctica se recomienda 24 GB o más para contexto moderado.
- VRAM estimada en GGUF: desde 2,07 GB en la variante Lite-Beam hasta varios GB según cuantización y longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para contexto completo de 3M tokens; RTX 4090 (24 GB) para BF16 con contexto reducido o GGUF con contexto medio.
- Cabe en GPU consumer: sí, mediante builds GGUF y el runtime mbloop-b2 de llama.cpp; la variante Lite-Beam de 2,07 GB está pensada para equipos modestos.
- Opciones de despliegue: transformers con loop_infer.py (implementación de referencia, no servidor rápido); llama.cpp con el fork mbloop-b2; terrabeam (CLI en Rust) que selecciona runtime, archivo, memoria de contexto largo y ventana máxima según la máquina; builds NVFP4 y MLX para NVIDIA y Apple Silicon respectivamente.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte que loop_infer.py es la implementación usada en evaluaciones y no un servidor rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B | 7,89B totales / ~1B activos | 3M tokens | MIT | Pesos BF16, GGUF, NVFP4, MLX |
| Moon-Beam 8B-A1B (modelo base) | ~8B totales / ~1B activos | No disponible | MIT | Hugging Face |
| Alternativas MoE de ~8B con contexto largo | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de la misma categoría, por lo que no es posible establecer una comparación cuantitativa fiable. La comparación más directa es con el modelo base Moon-Beam-8B-A1B, del que este es un fine-tuning con etapa de contexto largo y bucle añadido.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- El 8% de acierto en Staircase sin ayuda evidencia una dependencia fuerte del arnés para tareas de conversación larga: el modelo lee bien la evidencia, pero no la localiza por sí mismo.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- La implementación de referencia (loop_infer.py) no está optimizada para producción; para servir el modelo es necesario usar terrabeam o el fork de llama.cpp.
- Cargar el modelo con AutoModelForCausalLM y trust_remote_code=True proporciona únicamente el modelo de una sola pasada, sin el bucle, lo que cambia el comportamiento respecto al modelo evaluado.
- La licencia MIT permite uso comercial, pero conviene verificar las dependencias del código personalizado (loopmb.py, ling_patches.py) y del runtime mbloop-b2.
- El contexto de 3M tokens requiere hardware de gama alta o cuantización agresiva; en equipos consumer el contexto práctico será mucho menor.
- No se documentan sesgos conocidos, datos de entrenamiento ni procesos de alineación (RLHF/DPO) en la información disponible.
- El repositorio tiene 0 likes y ~2.000 descargas, lo que sugiere una adopción todavía limitada y poca validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Build NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Build MLX 4-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Build MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Checkpoint 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Adaptador Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Demo Staircase (memory belongs to the harness): https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness
- Runtime llama.cpp mbloop-b2: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- CLI terrabeam: https://github.com/chadstthomas-svg/terrabeam
