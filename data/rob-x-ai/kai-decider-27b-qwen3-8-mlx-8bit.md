# rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit

## Resumen

kai-decider-27b-qwen3.8 MLX 8-bit es una conversión a formato MLX del modelo kroonen-ai/kai-decider-27b-qwen3.8, un "decision model" construido sobre la arquitectura Qwen 3.5 y orientado a la clasificación de texto y a la toma de decisiones estructurada. No genera texto libre: lee un estado (por ejemplo, un JSON con datos de negocio) y una serie de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. Lo publica el usuario rob-x-ai dentro de la competición White Circle Halo, con la licencia propietaria muse-spark-open.

El modelo cuenta con 26.895.993.856 parámetros (aproximadamente 27 mil millones) y se distribuye cuantizado a 8 bits en formato afín con tamaño de grupo 64, lo que ocupa 28,6 GB en el repositorio. La conversión se realizó con mlx-lm en el commit `3c5fda5` mediante el comando `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64`, pensado para Apple Silicon. Su relevancia actual reside en que propone un paradigma distinto al del chat generativo: en lugar de producir texto, emite distribuciones calibradas por tipo de pregunta, lo que lo hace útil para sistemas de decisión automatizados donde se necesita una probabilidad explícita y no una respuesta en lenguaje natural.

El autor reporta que la validación se hizo con mlx-lm sobre el backend CUDA de MLX (versión 0.32.5, una RTX PRO 6000), no sobre hardware Apple, comparando contra los resultados de evaluación del modelo bf16 original en transformers con las mismas preguntas. En OpenDecisions (40 preguntas) y JevBench (40) la opción superior coincide en todas las preguntas, con una brecha media de probabilidad de 0,005 y 0,002 respectivamente; en 200 preguntas de Typed Decisions la coincidencia es del 94,0% (brecha media 0,051, máxima 0,57) con una precisión de 0,685 frente a 0,670 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen 3.5, tag `qwen3_5`), adaptada a modelo de decisión |
| Parametros totales | 26.895.993.856 (aproximadamente 27B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (MLX); existe conversión 4-bit MLX y GGUF en repositorios hermanos |
| Idiomas soportados | inglés (`en`) |
| Licencia | muse-spark-open (licencia propietaria, `license: other`) |
| Formato de pesos | safetensors cuantizados en MLX (28,6 GB); también disponible bf16 safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen 3.5 (tag `qwen3_5`) y se especializa como modelo de decisión: en lugar de una cabeza de generación de texto convencional, el pipeline lee los logits del token previo a cada marca del prompt y los interpreta como probabilidades sobre las etiquetas de cada opción. La configuración de decisión (`DecisionConfig`) define tres tipos de pregunta: `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel más valor esperado). Las probabilidades se calibran con temperaturas por tipo definidas en `decision.json`: 1,01 para `choice`, 1,25 para `noul` y 0,969 para `score`.

Los detalles de entrenamiento se remiten al modelo base kroonen-ai/kai-decider-27b-qwen3.8: la model card indica que los datos de entrenamiento, la exposición a benchmarks y la licencia son "as in" el modelo original, sin reproducirlos aquí. Sí se documenta un control exhaustivo de contaminación: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y toda la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como ARC, Aegis 2.0, Amazon ESCI, Amazon reviews, BANKING77 y CLINC150, que se declaran como compartidos cuando un benchmark los cita como fuente o cuando al menos el 10% de sus filas coincidió.

## Capacidades

- Clasificación de texto y decisión estructurada: responde preguntas tipadas (`choice`, `noul`, `score`) sobre un estado de entrada.
- Salida probabilística calibrada: devuelve probabilidad por opción, probabilidad de verdadero o valor esperado según el tipo de pregunta.
- Procesamiento de estados JSON: acepta objetos estructurados (por ejemplo, facturas con campos de proveedor, importe, estado de pago y vencimiento).
- Razonamiento sobre criterios múltiples: evalúa cada criterio de una pregunta `choice` de forma independiente.
- Integración con transformers: usa `DecisionConfig`, `label_token_ids` y `process_scores` del módulo `transformers.decision`.
- Ejecución en Apple Silicon mediante MLX y en CUDA mediante el backend CUDA de MLX.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso conversacional según la información disponible.
- Capacidades multilingües: únicamente inglés.

## Casos de uso

- Clasificación de facturas y cuentas por cobrar: el modelo recibe un JSON con proveedor, importe, estado de pago y fecha de vencimiento, y devuelve la probabilidad de que la factura esté pagada, vencida o en borrador, además de la urgencia esperada. Es adecuado porque el ejemplo de la model card reproduce exactamente este escenario.
- Enrutamiento de tickets de soporte: con preguntas `choice` sobre categorías de intención (por ejemplo, las de BANKING77 o CLINC150) y una pregunta `noul` sobre si requiere escalado, se obtiene una decisión probabilística que puede alimentar un sistema de triaje.
- Moderación de contenido: preguntas `noul` sobre si un texto infringe una política concreta, con la probabilidad de verdadero como señal para umbrales configurables.
- Puntuación de riesgo en pipelines de decisión: preguntas `score` con niveles ("puede esperar", "esta semana", "hoy", "ahora") devuelven el valor esperado, útil para priorizar colas de trabajo.
- Evaluación de calidad de datos etiquetados: detección de errores de etiqueta en datasets mediante preguntas de decisión sobre pares texto-etiqueta (el modelo base se asocia a DecisionPivot reference: label_errors).
- Automatización de decisiones en aplicaciones macOS/iOS: al estar en formato MLX, puede ejecutarse localmente en Apple Silicon sin servidor, integrándose en apps nativas que necesiten clasificación con probabilidades calibradas.
- Investigación en calibración: sus temperaturas por tipo de pregunta y su salida probabilística lo hacen útil para estudiar calibración de modelos de decisión frente a modelos generativos.

## Benchmarks y rendimiento

El autor reporta una comparación de la versión MLX 8-bit contra el modelo bf16 original en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción superior | Brecha media de probabilidad | Precisión MLX 8-bit | Precisión bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,005 | no disponible | no disponible |
| JevBench | 40 | 100% | 0,002 | no disponible | no disponible |
| Typed Decisions | 200 | 94,0% | 0,051 (máx. 0,57) | 0,685 | 0,670 |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28,6 GB solo para los pesos en 8 bits; con overhead de activaciones y contexto se recomienda al menos 32-36 GB.
- GPU recomendadas: RTX PRO 6000 (usada por el autor para la validación), A100 40/80 GB, H100; en Apple Silicon, equipos con memoria unificada de 32 GB o más (M2 Max, M3 Max, M4 Max con 36 GB o superior).
- Cabe en GPU de consumo: RTX 4090 (24 GB) no cabe con los pesos de 8 bits; sería necesaria la conversión 4-bit MLX o el GGUF cuantizado. En Apple Silicon, un Mac con 32 GB de memoria unificada es el mínimo práctico.
- Opciones de despliegue: mlx-lm (requiere el commit `3c5fda5` o superior), con transformers >= 5.26 para el código de decisión; el repositorio GGUF permite llama.cpp y Ollama; la versión bf16 permite vLLM y TGI si se adapta el pipeline de decisión.
- Latencia y throughput: no disponibles. El autor no reporta cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8 MLX 8-bit (este) | 26,9B | no disponible | MLX safetensors 8-bit | muse-spark-open | Decisión probabilística |
| kroonen-ai/kai-decider-27b-qwen3.8 (bf16) | 26,9B | no disponible | safetensors bf16 | muse-spark-open | Decisión probabilística |
| rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit | 26,9B | no disponible | MLX safetensors 4-bit | muse-spark-open | Decisión probabilística, menor huella |
| rob-x-ai/kai-decider-27b-qwen3.8-GGUF | 26,9B | no disponible | GGUF | muse-spark-open | Decisión probabilística para llama.cpp/Ollama |

No se dispone en la información proporcionada de comparaciones con modelos de decisión de otros autores ni con clasificadores transformer estándar; esa comparativa figura como no disponible.

## Limitaciones y advertencias

- Modelo monolingüe en inglés: no soporta castellano ni otros idiomas según la model card.
- No es un modelo generativo: no produce texto libre, por lo que no sirve para chat, resumen ni generación de código.
- Licencia muse-spark-open: es una licencia propietaria (`license: other`), por lo que el uso comercial requiere revisar el texto de LICENSE-MUSE-SPARK-OPEN.md antes de desplegarlo en producción.
- Validación limitada: la comprobación de la cuantización se hizo sobre el backend CUDA de MLX, no sobre Apple Silicon, que es el objetivo declarado del formato.
- Deriva de cuantización: en Typed Decisions la coincidencia con el bf16 es del 94,0% y la brecha máxima de probabilidad llega a 0,57, lo que puede alterar decisiones en casos límite.
- Solapamiento de fuentes con benchmarks: aunque se eliminaron coincidencias exactas y near-duplicates, el entrenamiento comparte datasets de origen con varios benchmarks públicos (ARC, BANKING77, CLINC150, entre otros), lo que puede inflar los resultados en esas tareas.
- Riesgo de alucinación: aunque el modelo no genera texto, sus probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento, produciendo decisiones confiadas pero incorrectas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con estados JSON muy largos.
- Repositorio con 0 descargas y 1 like: ecosistema mínimo, sin validación independiente por parte de la comunidad.
- Dependencia de versiones concretas: requiere mlx-lm en el commit `3c5fda5` y transformers >= 5.26, lo que complica la reproducibilidad a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Conversión MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit de referencia): https://github.com/ml-explore/mlx-lm
