# tak633b/qwen3.5-4b-memt

## Resumen

small-memt es un experimento de investigación publicado por el usuario tak633b que parte de Qwen3.5-4B (cuantizado a 4 bits en MLX) y le añade dos componentes: un sidecar de memoria reescribible denominado MemT, con 275 millones de parámetros conectados a las 8 capas de atención completa del modelo base, y un mecanismo llamado Dual-Channel Reflective Sleep. Sobre esa base se entrena además una LoRA en las capas 12-31 siguiendo la receta de bucle en capas intermedias del repositorio jasontitus/dsv41-loop-eval. El conjunto se distribuye con un servidor HTTP compatible con la API de OpenAI para Apple Silicon.

El objetivo del trabajo es evaluar si un módulo de memoria externo y un esquema de razonamiento iterativo (repetir pasadas por capas intermedias) mejoran la retención y el uso de información factual en conversaciones sintéticas. El resultado principal es negativo en cuanto al bucle: la mejora medible proviene de la LoRA, no de las pasadas adicionales. El sidecar por sí solo responde correctamente 246 de 350 preguntas de un benchmark congelado, frente a 45 del modelo base sin memoria; con la LoRA se alcanzan 271-277 aciertos, y el bucle a T=2 no supera de forma significativa al control de una sola pasada.

Se trata, por tanto, de un registro de experimento reproducible (código, datos de entrenamiento y evaluación, checkpoints y salidas) más que de un modelo listo para producción. Su interés es metodológico: documenta con rigor una hipótesis de arquitectura y su refutación parcial sobre hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con sidecar de memoria MemT sobre las 8 capas de atención completa y LoRA en capas 12-31 |
| Parametros totales | 4B (modelo base) + 275M (sidecar MemT); LoRA de rango no especificado en la información disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (repo de 1,5 GB); safetensors no confirmado en la información disponible |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B en cuantización 4 bits para MLX. Sobre él se acopla un sidecar MemT de 275M parámetros que actúa como memoria reescribible y se conecta exclusivamente a las 8 capas de atención completa del transformer, dejando intactas las capas con atención lineal o eficiente. Encima se entrena una LoRA en las capas 12-31 con la receta de bucle en capas intermedias (mid-layer loop), que consiste en repetir T pasadas por un subconjunto de capas intermedias antes de continuar hacia la salida. El mecanismo Dual-Channel Reflective Sleep gestiona dos canales de consolidación de memoria, presumiblemente uno para el contexto inmediato y otro para conocimiento persistente, aunque la model card no detalla su implementación interna.

El entrenamiento de la LoRA incluye un 25% de filas de retención compuestas por chat general y prompts de tool calling, con un término KL hacia el modelo a T=1 para evitar el olvido catastrófico. Sin esas filas, el modelo a T=2 dejaba de responder a preguntas generales y dejaba de invocar herramientas. El bucle se aplica a todos los tokens de una petición de memoria (system prompt, turnos previos y cuerpos de tool calls), lo que mantiene la coherencia entre la ruta de evaluación y la ruta de servicio con prefill troceado y caché KV. Los datos de entrenamiento y evaluación son sintéticos, construidos con vocabulario y lecciones retenidas, en japonés e inglés, repartidos en cinco benchmarks.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Memoria reescribible de hechos y lecciones a través del sidecar MemT, con recuperación de información introducida en sesiones previas.
- Tool calling y function calling, preservados mediante las filas de retención con término KL.
- Razonamiento multi-paso mediante el bucle en capas intermedias (T=2, T=3), aunque sin ganancia medida frente a una sola pasada.
- Consolidación de memoria mediante Dual-Channel Reflective Sleep.
- Servidor HTTP compatible con la API de OpenAI para despliegue local en Apple Silicon.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre memorias externas en LLM: el repositorio incluye código, datos y checkpoints para reproducir el benchmark de 350 preguntas y comparar sidecar, LoRA y bucle en igualdad de condiciones.
- Evaluación de recetas de bucle en capas intermedias: sirve como caso controlado para medir si la repetición de pasadas aporta ganancia frente a una LoRA equivalente de una sola pasada, con métricas de NLL y de aciertos por benchmark.
- Asistentes personales con memoria persistente en local: el sidecar permite retener hechos de conversaciones anteriores en un Mac, sin enviar datos a la nube, con la salvedad de que solo se validó en benchmarks sintéticos.
- Prototipado de agentes con tool calling en Apple Silicon: el servidor compatible con OpenAI permite integrar el modelo en frameworks de agentes existentes sin adaptadores adicionales.
- Estudio de retención de capacidades tras fine-tuning: el diseño con filas de retención y término KL es un ejemplo replicable para evitar que el ajuste destruya el chat general y el uso de herramientas.
- Experimentación con cuantización MLX de 4 bits: el repo documenta la concordancia entre PyTorch en H100 y MLX en M5 Max (326-333 de 350 cadenas de predicción idénticas), útil para validar pipelines de cuantización.
- Docencia y divulgación: el registro de resultados negativos y el análisis de tipos de fallo constituyen material didáctico sobre metodología experimental en IA.

## Benchmarks y rendimiento

Benchmark congelado de 350 preguntas (japonés e inglés, cinco benches, sesiones sintéticas), decodificación greedy. Totales sobre 350:

| Condicion | PyTorch | MLX |
|---|---|---|
| Modelo base sin memoria | 44 | 45 |
| Modelo base con hoja de memoria en contexto (teacher) | 264 | 265 |
| Solo sidecar (v1b, T=1) | 245 | 246 |
| Bucle T=2, loop3b (300 pasos) | 272 | 271 |
| Bucle T=2, loop4b (300 pasos) | 277 | 276 |
| Bucle T=3, loop4b | no disponible | 274 |
| Control T=1, loop2ctl (300 pasos) | 274 | 271 |
| Control T=1, loop6ctl (300 pasos adicionales) | 276 | 277 |
| Control T=1, loop8ctl (rango 64, 300 pasos) | 275 | 275 |
| Control T=1, loop9ctl (coda LoRA en 8 capas) | 274 | 274 |
| Control T=1, loop7ctl (learning rate 1e-4) | 254 | 256 |

Desglose por bench en MLX (spot_20, dev_200, freeform_40, en_agg_50, behavior_40) para loop4b: 15, 169, 30, 41, 21. La ganancia de NLL del bucle T=2 sobre el sidecar es de +0,160 nat (loop4b), frente a +0,140 a +0,155 nat de los controles a T=1; la ganancia del módulo de entrada con sus puertas a cero se queda por debajo de 0,007 nat, sin alcanzar la regla de parada preinscrita de 0,01 nat en el paso 100. Ejecutar los pesos de control a T=2 o T=3 sin entrenamiento produce la misma cadena de salida que a T=1 en las 350 preguntas, porque las puertas de entrada son cero y la pasada extra recalcula la primera.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 1,5 GB, coherente con un modelo de 4B a 4 bits más el sidecar de 275M; se recomienda al menos 8 GB de memoria unificada para margen de caché KV y contexto.
- Hardware validado: MacBook Pro M5 Max para MLX y MacBook Air para mediciones parciales; H100 (vía Modal) para PyTorch.
- GPU consumer: el formato MLX está pensado para Apple Silicon; en GPUs NVIDIA habría que reconvertir los pesos, no documentado en la información disponible.
- Despliegue: servidor HTTP propio compatible con OpenAI incluido en el repo, sobre MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo señala que el bucle a T>1 incrementa el coste de tiempo sin beneficio medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tak633b/qwen3.5-4b-memt | 4B + 275M sidecar | no disponible | Si (MemT) | apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | No | no disponible en la información | Hugging Face |
| tak633b/inkling2-mini-memt (predecesor) | no disponible | no disponible | Si (MemT) | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (LLM pequeños con memoria persistente) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El bucle en capas intermedias no aporta ganancia medible: la diferencia entre T=2 y los controles a T=1 es de entre -1 y +5 preguntas sobre 350, dentro del ruido del benchmark.
- El benchmark es sintético, con vocabulario y lecciones retenidas, en solo dos idiomas; no hay evidencia de generalización a datos reales.
- El sidecar comete errores de corrupción de detalles de valor (22-32 casos según condición) y rechazos pese a conocer el hecho (1-12 casos).
- Sin las filas de retención con término KL, el modelo a T=2 deja de responder a preguntas generales y de invocar herramientas.
- Un learning rate de 1e-4 en la LoRA resulta inestable y degrada el resultado a 254-256.
- Soporte limitado a japonés e inglés; no se documenta castellano.
- Formato MLX y dependencia de Apple Silicon: no hay pesos GGUF ni safetensors estándar confirmados, lo que dificulta el despliegue en GPUs NVIDIA.
- Es un registro de experimento con 0 descargas y 0 likes; no hay validación externa ni mantenimiento garantizado.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones propias no detalladas en la información disponible.
- Riesgo de alucinación no cuantificado fuera del benchmark; los datos de fallo sugieren confusión entre elementos distintos en 8-15 casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/qwen3.5-4b-memt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Predecesor: https://huggingface.co/tak633b/inkling2-mini-memt
- Receta de bucle: https://github.com/jasontitus/dsv41-loop-eval
- Papers referenciados en los tags: arxiv:2604.06169, arxiv:2605.26099, arxiv:2606.03979, arxiv:2606.24752, arxiv:2610.02185 (disponibles en https://arxiv.org/abs/<id>)
