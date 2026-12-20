# tahamajs/qwen-2.5-0.5b-projection-factorized-attn-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-projection-factorized-attn-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Mohammad Taha Majlesi (Hoosha AI) dentro del proyecto NeuralOps Attention Zoo. El modelo parte de Qwen/Qwen2.5-0.5B y sustituye quirúrgicamente los bloques de atención de 18 de sus 24 capas por un módulo propio denominado `projection_factorized_attn` (atención lineal con factorización SVD de proyecciones), manteniendo 6 capas de atención cuadrática completa como anclas.

No es un modelo de propósito general, sino un artefacto de investigación sobre atención subcuadrática: el objetivo es validar si una atención factorizada puede recuperar calidad tras una cirugía de arquitectura mediante destilación de conocimiento en dos etapas sobre WikiText-2. El resultado es un modelo con perplejidad de validación de 3099.36, muy lejos del Qwen2.5-0.5B original, lo que lo sitúa como material de estudio de la técnica más que como modelo listo para producción.

El repositorio es pequeño (0.1 GB) y solo distribuye pesos de atención (`attention_weights.safetensors`, 76.62 MB), no el modelo completo en formato estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 con atención híbrida: 18/24 capas con `projection_factorized_attn` (atención lineal factorizada SVD) y 6/24 capas con atención cuadrática completa (índices 3, 7, 11, 15, 19, 23); patrón `hybrid_3_1` |
| Parametros totales | 0.5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó `seq_len=512` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo pesos de atención; requiere el modelo base Qwen2.5-0.5B y la librería `neuralops`) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Qwen2.5-0.5B (14 cabezas de query, 2 cabezas KV con GQA, `head_dim=64`, `hidden_size=896`) pero reemplaza la atención de 18 capas mediante `QwenAttentionAdapter`, que gestiona la expansión 7x de cabezas KV y el contrato de proyección de salida única (`Single-o_proj`). El módulo `ProjectionFactorizedAttention` soporta atención causal, bidireccional, cross-attention y GQA nativo, y está registrado en `ATTENTION_REGISTRY` de NeuralOps.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`): una etapa de alineación con backbone congelado (127 pasos, pérdida MSE + coseno por capa, coeficiente 0.25) y una segunda etapa de destilación multi-capa de representaciones (294 pasos, coeficiente 0.50). En total, 421 pasos de optimización en 180.2 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`. La perplejidad causal pasó de 1.657.112,85 (baseline post-cirugía, etapa 0) a 3099.36 tras la destilación, una reducción de 1.654.013,49 puntos. El pico de VRAM durante el entrenamiento fue de 16.847 MB en FP16 con autocast y parámetros maestros en FP32.

## Capacidades

- Generación de texto causal autoregresiva en inglés, con soporte conversacional según los tags del modelo.
- Soporte nativo de GQA en el módulo de atención, con expansión automática de cabezas KV.
- Atención híbrida que combina capas lineales factorizadas con anclas cuadráticas para preservar capacidad de modelado local.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Investigación en atención subcuadrática: el modelo sirve como banco de pruebas para evaluar cómo afecta la factorización SVD de proyecciones a la calidad del lenguaje, comparando la perplejidad tras cirugía y destilación frente al Qwen2.5-0.5B original.
- Experimentos de destilación de conocimiento: su pipeline reproducible (dos etapas, 421 pasos, 180 s) permite estudiar técnicas de recuperación de calidad tras modificar la arquitectura de atención.
- Benchmarking de módulos de atención: el registro `ATTENTION_REGISTRY` de NeuralOps permite intercambiar el módulo `projection_factorized_attn` por otros y comparar resultados bajo la misma topología `hybrid_3_1`.
- Docencia y divulgación técnica: ilustra de forma concreta una cirugía de arquitectura sobre un modelo pequeño, con telemetría completa de perplejidad antes y después.
- Validación de adaptadores GQA: el `QwenAttentionAdapter` con expansión 7x de cabezas KV puede reutilizarse en modelos Qwen2.5 de mayor tamaño para probar el mismo patrón híbrido.
- Prototipado de inferencia con `neuralops.hub.load_surgeried_model`: permite cargar el checkpoint quirúrgico en una línea para pruebas de generación en entornos de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 3099.36 |

Telemetría de entrenamiento declarada:

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 0 (post-cirugía, zero-shot) | Perplejidad causal | 1.657.112,85 |
| Stage 1 (alineación, backbone congelado) | Pasos / tiempo | 127 / 54,1 s |
| Stage 2 (destilación multi-capa) | Pasos / tiempo | 294 / 125,8 s |
| Total | Pasos / tiempo | 421 / 180,2 s |
| Final | Perplejidad de validación | 3099.36 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el checkpoint de atención añade 76.62 MB. La inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100) es suficiente; el cuello de botella no es la memoria sino la disponibilidad de la librería `neuralops`.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model` o aplicando `apply_qwen_attention_surgery` sobre Qwen2.5-0.5B con `transformers`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos parcial (solo atención) complica el despliegue estándar.
- Latencia y throughput: no disponibles. El entrenamiento usó `seq_len=512` y pico de 16.847 MB de VRAM en FP16 con parámetros maestros FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-projection-factorized-attn-wikitext2` | 0.5B | No disponible (entrenado a 512) | 3099.36 (declarada, no verificada) | MIT | Pesos de atención parciales en HF |
| Qwen/Qwen2.5-0.5B (base) | 0.5B | 32.768 tokens (según Qwen2.5) | No disponible en la información proporcionada | Apache 2.0 (según Qwen2.5) | Modelo completo en HF |
| Otros checkpoints del NeuralOps Attention Zoo | 0.5B | No disponible | No disponible | MIT | Pesos de atención parciales en HF |

La comparativa directa con el modelo base no es posible con los datos proporcionados, ya que la perplejidad de Qwen2.5-0.5B en WikiText-2 no figura en la información disponible. La diferencia de licencia (MIT frente a Apache 2.0 del base) y el hecho de que este repositorio solo distribuya pesos de atención son diferencias relevantes.

## Limitaciones y advertencias

- Perplejidad muy elevada (3099.36) en comparación con lo esperable en un modelo de 0.5B entrenado sobre lenguaje natural; el modelo no es apto para generación de texto de calidad en producción.
- Solo se distribuyen pesos de atención (`attention_weights.safetensors`); es imprescindible descargar Qwen/Qwen2.5-0.5B y aplicar la cirugía con `neuralops` antes de cargar el checkpoint.
- Dependencia de la librería `neuralops` y de scripts específicos (`scripts.benchmarks.qwen_zoo_train_mix.apply_qwen_attention_surgery`), lo que limita la portabilidad a ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Entrenado exclusivamente sobre WikiText-2 en inglés; no hay evidencia de capacidades multilingües ni de generalización fuera del dominio.
- La métrica de perplejidad está marcada como no verificada (`verified: false`) en el model-index.
- Riesgo de alucinación elevado dado el bajo rendimiento del modelo tras la cirugía y la destilación limitada (421 pasos).
- No se declaran evaluaciones de sesgo, seguridad ni robustez.
- Aunque la licencia es MIT, el uso comercial del modelo base Qwen2.5-0.5B está sujeto a su propia licencia (Apache 2.0 según la información pública de Qwen2.5, no confirmada en esta ficha).
- El idioma declarado es solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-projection-factorized-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
