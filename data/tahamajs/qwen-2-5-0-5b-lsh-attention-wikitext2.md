# tahamajs/qwen-2.5-0.5b-lsh-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-lsh-attention-wikitext2` es un checkpoint derivado de Qwen/Qwen2.5-0.5B en el que el autor (Mohammad Taha Majlesi, proyecto NeuralOps / Hoosha AI) ha sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por un operador de atención subcuadrática basado en Locality-Sensitive Hashing (LSH Attention, estilo Reformer), manteniendo 6 capas con atención cuadrática completa como anclas. El resultado se ha destilado posteriormente sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) en dos fases de knowledge distillation.

El interés del modelo es fundamentalmente experimental: sirve como banco de pruebas reproducible para evaluar la viabilidad de operadores de atención subcuadrática en modelos de lenguaje pequeños (0,5B parámetros, hidden_size 896, 14 cabezas de consulta y 2 de clave/valor con GQA) y para medir el coste de recuperación tras una cirugía arquitectónica agresiva. La perplejidad final en validación de WikiText-2 es 709,91, muy lejos de la de un Qwen2.5-0.5B intacto, lo que refleja que el modelo no está pensado para uso en producción sino para investigación sobre eficiencia de atención.

No es un modelo conversacional listo para usuario final: es un artefacto de investigación con licencia MIT, librería `neuralops`, y requiere cargar el código de NeuralOps para aplicar la cirugía de atención antes de instanciar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cirugía de atención híbrida `hybrid_3_1`: 18/24 capas con LSH Attention (Reformer-style) y 6/24 capas con atención cuadrática completa (índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | ~0,5B (heredados de Qwen2.5-0.5B; hidden_size 896, 14 query heads, 2 KV heads, head_dim 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente en la información proporcionada (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP16/BF16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 917,45 MB + `attention_weights.safetensors` 59,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B y aplica una cirugía de atención mediante `QwenAttentionAdapter`: se sustituyen las proyecciones de `Qwen2Attention` (14 query heads, 2 KV heads, head_dim 64, hidden_size 896) por el operador `LSHAttention` del registro `ATTENTION_REGISTRY` de NeuralOps, con expansión automática 7x de KV heads cuando es necesario y contrato de `o_proj` único. El patrón `hybrid_3_1` intercala tres capas LSH por cada capa cuadrática completa, dejando las capas 3, 7, 11, 15, 19 y 23 como anclas cuadráticas. El módulo LSH soporta causalidad, bidireccionalidad, cross-attention y GQA nativo, pero no RoPE nativo (`supports_rope: N/A`).

El entrenamiento consiste en una knowledge distillation en dos etapas sobre WikiText-2: la etapa 1 (Frozen-Backbone Alignment, 119 pasos, 54,5 s) congela el backbone y alinea representaciones con pérdida MSE + coseno por capa (peso 0,25) con `lm_head` bypassado; la etapa 2 (Multi-Layer Representation KD, 273 pasos, 125,5 s) repite el esquema con peso 0,50. En total, 392 pasos de optimización en 180,3 s con `seq_len=512`, `grad_accum=4`, `topk=64` y un pico de VRAM de 16.540 MB en FP16 autocast con parámetros maestros en FP32. La perplejidad causal pasó de 233.308,17 (etapa 0, post-cirugía sin destilar) a 709,91 tras la destilación, una delta de -232.598,26.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Atención causal con soporte de GQA nativo en las capas LSH.
- Atención bidireccional y cross-attention disponibles a nivel de módulo (`supports_bidirectional=Yes`, `supports_cross_attention=Yes`), aunque el checkpoint está orientado a generación causal.
- Capacidad de razonamiento, código o matemáticas: no evaluada en la información disponible y previsiblemente muy degradada respecto al base por la perplejidad de 709,91.
- Tool calling / function calling: no disponible (no es una capacidad del checkpoint).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no; el modelo está etiquetado solo como `en`.
- Capacidades especiales: banco de pruebas para operadores de atención subcuadrática (LSH estilo Reformer) y distillation post-cirugía; no incluye thinking mode, visión ni audio.

## Casos de uso

- Investigación sobre atención subcuadrática: usar el checkpoint como referencia reproducible para medir cómo afecta sustituir 18/24 capas por LSH Attention a la perplejidad en WikiText-2, comparando con la línea base Qwen2.5-0.5B (perplejidad de referencia no disponible en la información).
- Estudio de recuperación post-cirugía: analizar la curva de perplejidad etapa 0 (233.308,17) frente a etapa 2 (709,91) para diseñar mejores protocolos de knowledge distillation en modelos pequeños.
- Benchmarking de implementaciones de LSH Attention: comparar la implementación `LSHAttention` de NeuralOps con alternativas (Reformer, Performer, Linformer) sobre el mismo backbone y dataset.
- Prototipado de eficiencia computacional: medir memoria y latencia de atención subcuadrática frente a cuadrática en secuencias de 512 tokens, usando el pico de VRAM de 16.540 MB como referencia del pipeline de entrenamiento.
- Docencia y divulgación: ejemplo didáctico de cirugía de atención en un transformer real, con telemetría detallada (pasos, tiempos, delta de perplejidad) publicada en la model card.
- Validación de integración con NeuralOps: probar la API `load_surgeried_model` del hub de NeuralOps y el flujo de `apply_qwen_attention_surgery` con el patrón `hybrid_3_1` antes de aplicarlo a modelos mayores.
- Generación de texto en inglés de baja exigencia: utilizable para completar frases cortas en tareas exploratorias, aunque la perplejidad de 709,91 desaconseja cualquier uso en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| qwen-2.5-0.5b-lsh-attention-wikitext2 | Salesforce/wikitext (wikitext-2-raw-v1) | validation | Perplexity | 709,91 |
| qwen-2.5-0.5b-lsh-attention-wikitext2 (etapa 0, post-cirugía sin KD) | Salesforce/wikitext (wikitext-2-raw-v1) | validation | Perplexity | 233.308,17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: no indicada explícitamente; el repo ocupa 0,1 GB y los safetensors suman ~976,69 MB, por lo que en FP16 el modelo cabe holgadamente en GPUs consumer de 4-8 GB (el propio autor reporta 16.540 MB de pico durante el entrenamiento con FP16 autocast y parámetros maestros FP32, no en inferencia).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para inferencia en FP16; para reproducir el entrenamiento de destilación se necesita al menos ~16,5 GB (p. ej. RTX 4090 24 GB, A100, H100).
- Cabe en consumer GPU: sí, en RTX 3060/4060 8 GB o superiores en FP16, y previsiblemente en GPUs de 4 GB si se cuantiza (no se publican pesos cuantizados).
- Opciones de despliegue: `neuralops.hub.load_surgeried_model` (recomendado por el autor) o `transformers` + `apply_qwen_attention_surgery` con el script `scripts.benchmarks.qwen_zoo_train_mix`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no funcionen sin adaptar el operador LSH.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/qwen-2.5-0.5b-lsh-attention-wikitext2 | ~0,5B | no disponible | 709,91 (val, autor) | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B | ~0,5B | 32.768 tokens (según especificaciones públicas de Qwen2.5) | no disponible en la información proporcionada | Apache 2.0 (según el modelo base) | Hugging Face |
| Reformer (Google Research) | ~0,5B (variantes) | no disponible | no disponible | Apache 2.0 | GitHub / research |

La comparativa con Reformer es cualitativa: el checkpoint usa LSH Attention estilo Reformer pero sobre un backbone Qwen2.5, por lo que no es directamente comparable en rendimiento sin datos propios. No hay benchmarks publicados que permitan comparar numéricamente con alternativas subcuadráticas (Performer, Linformer) en la información disponible.

## Limitaciones y advertencias

- Perplejidad muy alta (709,91 en WikiText-2 validation) frente a lo esperable en un Qwen2.5-0.5B intacto; el modelo no es apto para uso en producción ni para generación de texto de calidad.
- La cirugía de atención degrada severamente el rendimiento inicial (perplejidad 233.308,17 antes de la destilación), y la recuperación es parcial.
- Sesgos conocidos: hereda los sesgos del corpus WikiText-2 y del modelo base Qwen2.5-0.5B; no se han evaluado sesgos en la información disponible.
- Riesgo de alucinación: alto, coherente con la perplejidad reportada.
- Limitaciones de idioma: solo inglés (`en`); no hay soporte multilingüe evaluado.
- Restricciones de licencia: MIT en este checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según las especificaciones públicas de Qwen2.5); verificar compatibilidad antes de uso comercial.
- Caveat de producción: requiere el código de NeuralOps (`apply_qwen_attention_surgery`, `LSHAttention`) para cargar los pesos correctamente; no es un checkpoint estándar de `transformers` sin esa cirugía.
- El módulo LSH no soporta RoPE nativo (`supports_rope: N/A`), lo que puede afectar a la extrapolación de contexto más allá de los 512 tokens usados en entrenamiento.
- Los resultados de benchmarks están marcados como `verified: false`; no han sido reproducidos de forma independiente.
- El repositorio tiene 64 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lsh-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
