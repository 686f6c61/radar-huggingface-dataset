# tahamajs/qwen-2.5-0.5b-rpc-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-rpc-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor, Mohammad Taha Majlesi (Hoosha AI), ha sustituido quirúrgicamente parte de los bloques de atención del decoder por un operador propio denominado `rpc_attention` (Random Projection Compressed Attention), perteneciente a su librería NeuralOps. El modelo no se ha entrenado desde cero: se parte del modelo base de Qwen y se reemplazan 18 de las 24 capas de atención con el nuevo operador, conservando 6 capas con atención cuadrática completa como anclas.

El interés del checkpoint es fundamentalmente de investigación: sirve como banco de pruebas para evaluar si una atención subcuadrática basada en proyecciones aleatorias comprimidas puede recuperar calidad de lenguaje tras una cirugía de atención agresiva, medida en perplejidad sobre WikiText-2. El autor documenta un proceso de destilación de conocimiento en dos etapas que reduce la perplejidad de validación desde 49 413,90 (baseline post-cirugía sin entrenar) hasta 246,16 tras 375 pasos de optimización.

Se distribuye bajo licencia MIT, con pesos safetensors de solo atención (80,52 MB), y está etiquetado para inglés y generación de texto. No es un modelo pensado para producción: es un artefacto de ablación arquitectónica con telemetría de entrenamiento detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con atención híbrida: 18/24 capas con `rpc_attention` y 6/24 capas con atención cuadrática completa (patrón `hybrid_3_1`, anclas en índices 3, 7, 11, 15, 19 y 23) |
| Parametros totales | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B tiene 0,5B; el repo de pesos ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento de destilación usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de uso carga en `torch.float16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (80,52 MB), `config.json` (2,2 KB), `tokenizer.json` (10,89 MB), `training_metrics.json` (369 B) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugía de atención mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática de cabezas KV de 7x donde es necesario y un contrato de bypass con una única `o_proj`. El patrón `hybrid_3_1` intercala tres capas con `rpc_attention` por cada capa de atención cuadrática completa, dejando 6 capas ancla sin modificar. El módulo `RPCAttention` soporta atención causal, bidireccional y cross-attention, pero no soporta GQA nativo ni Rotary Position Embedding (`supports_rope: N/A`), y es un operador de atención personalizado (`is_custom_attention: Yes`).

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) ejecutó 114 pasos en 54,4 s con `lm_head` bypassado y pérdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 261 pasos en 125,7 s con MSE + coseno por capa con peso 0,50. En total, 375 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 17 556 MB en autocast FP16 con parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 49 413,90 (baseline zero-shot post-cirugía) a 246,16 tras la destilación (delta de -49 167,74).

## Capacidades

- Generación de texto autorregresiva causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención causal, bidireccional y cross-attention a nivel de módulo (`RPCAttention`), aunque el checkpoint está configurado para generación causal.
- Capacidad de razonamiento, código y matemáticas: no documentada específicamente para este checkpoint; hereda lo que conserve del modelo base tras la cirugía, sin métricas publicadas.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repo.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve para reproducir y analizar el efecto de sustituir atención cuadrática por `rpc_attention` en un transformer pequeño, comparando la perplejidad de WikiText-2 (246,16) frente al baseline post-cirugía (49 413,90) y frente al modelo base.
- Ablación de topologías híbridas: con el patrón `hybrid_3_1` y las anclas documentadas, se puede estudiar cómo varía la calidad al cambiar el número y la posición de capas cuadráticas preservadas.
- Validación de la librería NeuralOps: sirve como ejemplo ejecutable de `load_surgeried_model` y del flujo `apply_qwen_attention_surgery` para desarrolladores que integren el `ATTENTION_REGISTRY`.
- Destilación de conocimiento como técnica de recuperación: el repo documenta telemetría completa (pasos, tiempos, VRAM, pérdidas) que puede usarse como referencia para diseñar pipelines de KD en modelos de menos de 1B.
- Docencia y divulgación: ejemplo compacto (repo de 0,1 GB, VRAM de entrenamiento de ~17,5 GB) para explicar cirugía de atención y destilación por capas en un modelo de 0,5B.
- Benchmarking de operadores de atención: el checkpoint permite medir perplejidad y latencia de `rpc_attention` en un entorno controlado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 246,16 |

Telemetría de entrenamiento declarada por el autor:

| Metrica / etapa | Valor | Notas |
|---|---:|---|
| Perplejidad causal pre-KD (etapa 0) | 49 413,90 | Baseline zero-shot post-cirugía |
| Perplejidad causal post-KD | 246,16 | Perplejidad final de validación |
| Delta de perplejidad | -49 167,74 | Recuperación tras destilación |
| Etapa 1 (alineamiento con backbone congelado) | 114 pasos (54,4 s) | `lm_head` bypassado; MSE + coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 261 pasos (125,7 s) | MSE + coseno por capa (0,50) |
| Pasos y tiempo totales | 375 pasos / 180,4 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM en GPU | 17 556 MB | Autocast FP16 con parámetros maestros FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 0,1 GB y el ejemplo carga el modelo base en `torch.float16`, por lo que la inferencia en FP16 de un modelo de 0,5B debería caber holgadamente en GPUs de consumo, aunque no se publica una cifra concreta.
- VRAM documentada para entrenamiento (destilación): pico de 17 556 MB en autocast FP16 con parámetros maestros FP32, lo que corresponde a una GPU de 24 GB o superior.
- GPU recomendadas: no disponibles en la información proporcionada; por el pico de VRAM de entrenamiento, una RTX 3090/4090 (24 GB) o A100/H100 serían suficientes para reproducir la destilación.
- ¿Cabe en GPU de consumo? No se indica explícitamente, pero el tamaño del checkpoint (0,1 GB) y el modelo base de 0,5B sugieren que sí; no se especifican modelos concretos.
- Opciones de despliegue: la model card documenta dos vías: (1) carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`, y (2) la API universal `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp/Ollama no son aplicables sin conversión.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de entrenamiento (180,4 s para 375 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-rpc-attention-wikitext2` | ~0,5B (base Qwen2.5-0.5B) | No disponible | PPL WikiText-2 val: 246,16 | MIT | Hugging Face, pesos safetensors de solo atención |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | No disponible | Repositorio Hoosha AI en Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de otros checkpoints comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Perplejidad muy alta: 246,16 en WikiText-2 es un valor elevado para un modelo de 0,5B, lo que indica que la calidad de generación es limitada y que el checkpoint no está pensado para uso en producción.
- El resultado de perplejidad está declarado por el autor y marcado como `verified: false`; no ha sido verificado de forma independiente.
- El módulo `RPCAttention` no soporta GQA nativo ni Rotary Position Embedding (`supports_rope: N/A`), lo que puede afectar a la coherencia en secuencias largas y a la compatibilidad con el ecosistema estándar de Qwen.
- El entrenamiento se realizó con `seq_len=512` y sobre un único dataset (WikiText-2), por lo que el dominio y la longitud de contexto efectiva están muy acotados.
- Solo inglés: no hay soporte multilingüe documentado.
- Requiere código externo para cargar los pesos: no es un checkpoint `transformers` estándar, sino pesos de atención que deben aplicarse sobre el modelo base con `apply_qwen_attention_surgery` o `load_surgeried_model`; esto complica su integración en pipelines convencionales.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia, que debe verificarse antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible; dado el tamaño y la perplejidad, es previsible que sea alto.
- Sesgos: no documentados; el modelo base Qwen2.5-0.5B puede arrastrar sesgos de sus datos de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-rpc-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps (enlace truncado en la model card)
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
