# tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-adasplash-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` publicado por el usuario `tahamajs` dentro del proyecto NeuralOps (Attention Surgery Zoo). Se trata de un experimento de cirugía de atención: 18 de las 24 capas del decodificador Qwen2 han sido sustituidas por el operador `adasplash_attention` (AdaSplashAttention, con α-entmax y radio local de splash), manteniendo 6 capas ancla con la atención GQA softmax original de Qwen2 (topología híbrida 3:1). Tras el trasplante, el modelo se destiló en dos etapas sobre WikiText-2 para recuperar la calidad perdida.

El modelo conserva la arquitectura base de Qwen2.5-0.5B: 494 millones de parámetros, 24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 cabezas KV (GQA), con RoPE (θ = 1.000.000). Su relevancia es fundamentalmente metodológica: documenta de forma reproducible el impacto de sustituir atención softmax por atención subcuadrática en un modelo causal pequeño y cuantifica la recuperación mediante destilación de representaciones ocultas.

El resultado final es un modelo de generación de texto en inglés con una perplejidad de 251,72 en WikiText-2, frente a los 15,38 del profesor original. Es, por tanto, una pieza de investigación sobre eficiencia de atención y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con topología híbrida 3:1 (18 capas `adasplash_attention` + 6 capas GQA softmax nativas), GQA, RoPE (θ = 1.000.000) |
| Parametros totales | 494 millones (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se realizó a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1.021,37 MB, más un adaptador) |
| Idiomas soportados | Inglés (`en` en la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | FP16 completo (safetensors/PyTorch) más adaptador; librería `neuralops` |
| Tamano del repositorio | 1,6 GB |
| Libreria | `neuralops` |
| Modelo base | `Qwen/Qwen2.5-0.5B` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B (24 bloques decodificadores, D = 896, H_q = 14, H_kv = 2, d_h = 64). La cirugía aplica una ratio determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `adasplash_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global y recuperación. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única proyección de salida y expansión de cabezas KV de 2 a 14. El operador AdaSplashAttention combina α-entmax con un radio local de splash y dispone de despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 95 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr = 2,0e-4, weight decay 0,01, clipping 1,0), AMP FP16 con GradScaler y pesos maestros FP32, minimizando MSE por capa más 0,25 × (1 − coseno). La etapa 2 (70 % del presupuesto, 220 pasos) aplica destilación de representaciones de extremo a extremo sobre los 24 flujos residuales con lr = 6,0e-5 y un peso de 0,50 en el término coseno, omitiendo `lm_head`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Razonamiento y generación de código heredados del modelo base Qwen2.5-0.5B, aunque degradados por la pérdida de calidad tras la cirugía y la destilación.
- Soporte de atención causal con GQA y RoPE.
- Capacidad de ejecutar atención subcuadrática en 18 de las 24 capas mediante `adasplash_attention`.
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (la model card declara únicamente inglés).

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint sirve como referencia reproducible para medir el coste de sustituir atención softmax por AdaSplashAttention en un modelo causal de 0,5B, comparando la perplejidad antes y después de la destilación.
- Estudio de destilación de representaciones ocultas: los datos de telemetría (PPL zero-shot de 470.312,09 tras el trasplante y 251,72 tras la destilación) permiten reproducir y validar protocolos de alineación de subespacios con backbone congelado.
- Benchmarking de kernels: al despachar en tres niveles (CUDA, Triton, PyTorch), el modelo es útil para comparar latencia y corrección numérica de implementaciones de atención en GPU de consumo como la RTX 3090.
- Docencia y divulgación técnica: ilustra de forma concreta qué ocurre al trasplantar operadores de atención en un transformer preentrenado y cómo se recupera parcialmente el rendimiento mediante destilación.
- Experimentos de ablación de topología híbrida: la ratio 3:1 (18/24 capas) permite estudiar el equilibrio entre eficiencia lineal y capacidad de recuperación de cabezas de inducción en modelos pequeños.
- Prototipado de pipelines de eficiencia: integrable en flujos de investigación que evalúen operadores alternativos antes de escalar a modelos mayores, siempre que no se requiera calidad de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros), medidos en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size 8 y grad_accum 4:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax exacta |
| Perplejidad del estudiante zero-shot tras el trasplante | 470.312,09 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 251,72 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | −470.060,37 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación desde el pico zero-shot |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los pesos (1.021,37 MB), más overhead de activaciones y del adaptador; el repositorio ocupa 1,6 GB.
- GPU recomendadas: el autor realizó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones (0 MB de VRAM del profesor en GPU). Para inferencia, cualquier GPU con al menos 2-3 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería declarada es `neuralops`, que implementa el operador `adasplash_attention` con despacho CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, el despliegue estándar requeriría la librería NeuralOps o una conversión manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2` | 494 M | No disponible (base: 32.768) | 251,72 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| `Qwen/Qwen2.5-1.5B` | 1.500 M | 32.768 | No disponible en la información proporcionada | Apache 2.0 (según el modelo base) | Hugging Face, transformers |

La comparativa relevante es frente al propio profesor: el estudiante con AdaSplashAttention queda a una perplejidad 16 veces mayor (251,72 frente a 15,38), lo que cuantifica el coste de la cirugía de atención en este tamaño. No se dispone de datos de otros modelos con atención subcuadrática equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad post-destilación (251,72) es aproximadamente 16 veces la del modelo base (15,38), por lo que no es apto para producción sin un ajuste adicional sustancial.
- El modelo es un artefacto de investigación: la model card lo presenta como parte de un zoo de cirugía de atención, no como un modelo generalista.
- Riesgo elevado de alucinación y de generación incoherente derivado de la pérdida de capacidad predictiva.
- Idioma: solo inglés declarado; no hay evidencia de capacidades multilingües.
- Longitud de contexto: no documentada para el checkpoint; la evaluación se hizo a 512 tokens y no se garantiza el comportamiento a contextos largos.
- Dependencia de la librería `neuralops`: el operador `adasplash_attention` no forma parte de `transformers`, lo que limita la portabilidad y el despliegue con herramientas estándar.
- Benchmarks no verificados: los resultados de perplejidad están marcados como `verified: false` en el model-index.
- Licencia MIT declarada, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el modelo base), por lo que conviene revisar las condiciones combinadas antes de un uso comercial.
- Sin soporte documentado de tool calling, agentes, visión ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de AdaSplashAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
