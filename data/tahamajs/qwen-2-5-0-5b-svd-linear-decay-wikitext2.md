# tahamajs/qwen-2.5-0.5b-svd-linear-decay-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-svd-linear-decay-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Mohammad Taha Majlesi (Hoosha AI) en el que los bloques de atención del decoder han sido sustituidos quirúrgicamente por un módulo de atención lineal denominado `svd_linear_decay` (`DecayDecayLinearAttention`), perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo es demostrar que es posible reemplazar la atención cuadrática estándar por una recurrencia lineal de coste O(N) combinando factorización de rango bajo (SVD) con un kernel de decaimiento temporal exponencial, y recuperar después la calidad mediante destilación de conocimiento en dos etapas.

La cirugía sigue el patrón `hybrid_3_1`: 18 de las 24 capas del transformer usan `svd_linear_decay` y 6 capas conservan atención cuadrática completa como anclas (índices 3, 7, 11, 15, 19 y 23). El modelo base es Qwen/Qwen2.5-0.5B (896 de dimensión oculta, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`), y el ajuste se realizó sobre WikiText-2 (`wikitext-2-raw-v1`) con 225 pasos de optimización en dos fases.

Es relevante ahora porque documenta de forma transparente la telemetría completa de una cirugía de atención subcuadrática: perplexity antes y después de la destilación (406 957,26 → 3 008,38), tiempos, pasos y VRAM pico (12 935 MB). No obstante, la perplexity final es muy elevada en términos absolutos, por lo que debe interpretarse como un artefacto de investigación sobre atención lineal, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con atención híbrida: 18/24 capas `svd_linear_decay` + 6/24 capas de atención cuadrática completa |
| Parametros totales | 0,5 B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `seq_len=512`; contexto nativo de Qwen2.5-0.5B no declarado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en FP16; no se publican artefactos GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 76,62 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El módulo `DecayDecayLinearAttention` implementa una atención lineal con recurrencia de estado \(S_t = \lambda S_{t-1} + K_t^\top V_t\), \(O_t = Q_t S_t\), apoyada en factorización SVD de rango bajo y un kernel de decaimiento de recencia exponencial, con prefix-scan acumulativo por chunks para evitar la materialización de matrices N×N. El módulo declara soporte causal, bidireccional, cross-attention y GQA nativo, y no usa RoPE (`supports_rope: N/A`). El adaptador `QwenAttentionAdapter` mapea las proyecciones de Qwen2Attention (14 cabezas Q, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática 7x de cabezas KV y contrato de bypass con una única `o_proj`.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre WikiText-2: una etapa 1 de alineación con backbone congelado (69 pasos, 54,6 s, `lm_head` omitido, pérdida MSE + coseno sobre estados ocultos con peso 0,25) y una etapa 2 de destilación multi-capa (156 pasos, 125,9 s, peso 0,50). En total, 225 pasos y 180,8 s con `seq_len=512`, `grad_accum=4` y `topk=64`, en FP16 autocast con parámetros maestros en FP32. La perplexity causal pasó de 406 957,26 antes de la destilación a 3 008,38 después, lo que indica recuperación parcial pero insuficiente respecto al modelo base.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Atención subcuadrática O(N) en 18 de las 24 capas, con 6 capas de atención cuadrática completa como anclas.
- Soporte nativo de GQA en el módulo de atención sustituido.
- Soporte de cross-attention y atención bidireccional a nivel de módulo (no explotado en el pipeline `text-generation`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas al inglés (`language: en`).
- No se mencionan etiquetas think en la ficha.

## Casos de uso

- Investigación sobre atención lineal: el checkpoint permite reproducir y auditar el patrón `hybrid_3_1` y comparar la perplexity con y sin destilación, gracias a la telemetría publicada (406 957,26 → 3 008,38).
- Experimentos de ablación de atención subcuadrática: sirve como punto de partida para variar el número de capas sustituidas o el ratio híbrido y medir el impacto en WikiText-2 con el mismo protocolo.
- Validación de adaptadores de cirugía: el `QwenAttentionAdapter` con expansión 7x de cabezas KV y contrato Single-`o_proj` puede probarse sobre otros checkpoints Qwen2.5 del mismo linaje.
- Docencia y demostración de destilación por capas: los 225 pasos y 180,8 s de entrenamiento con VRAM pico de 12 935 MB hacen viable reproducir el pipeline en una GPU de 16 GB.
- Pruebas de integración con la librería NeuralOps: el ejemplo `load_surgeried_model` permite verificar la carga modular de pesos quirúrgicos desde el Hub en una sola llamada.
- Benchmarking de kernels de decaimiento exponencial: el prefix-scan por chunks y la recurrencia `S_t = λ S_{t-1} + K_t^T V_t` son candidatos a medir throughput frente a atención densa en secuencias largas.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de agentes: la perplexity de 3 008,38 en WikiText-2 indica una calidad muy inferior a la del modelo base.

## Benchmarks y rendimiento

| Modelo | Dataset / split | Metrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-svd-linear-decay-wikitext2 | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 3 008,38 (no verificado) |
| qwen-2.5-0.5b-svd-linear-decay-wikitext2 (Stage 0, antes de KD) | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 406 957,26 |
| Qwen/Qwen2.5-0.5B (base) | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | no disponible en la informacion proporcionada |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. El único dato declarado por el autor es la perplexity de validación en WikiText-2, marcada como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los 0,5 B de parámetros, más overhead de activaciones y del kernel de atención lineal; el repositorio ocupa 0,1 GB porque solo contiene los pesos de atención (76,62 MB).
- VRAM de entrenamiento observada: 12 935 MB de pico en FP16 autocast con parámetros maestros en FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más es suficiente para inferencia en FP16; para reproducir la destilación se necesita al menos 16 GB (RTX 4090, A100 40 GB, H100).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se publican artefactos GGUF, por lo que llama.cpp, Ollama y LM Studio no son utilizables sin conversión previa. vLLM y TGI no están soportados de forma nativa al requerir el módulo de atención personalizado.
- Latencia y throughput estimados: no disponible. El único dato temporal es el entrenamiento (225 pasos en 180,8 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-svd-linear-decay-wikitext2 | 0,5 B | no disponible | 3 008,38 | MIT | Hugging Face (83 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | no disponible en esta ficha | no disponible | Apache 2.0 (según el modelo base) | Hugging Face |
| Alternativas de atención lineal sobre transformers pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa se limita al modelo base Qwen2.5-0.5B, del que no se incluye perplexity en esta ficha.

## Limitaciones y advertencias

- Calidad muy degradada: la perplexity de 3 008,38 en WikiText-2 es órdenes de magnitud superior a la esperable en un modelo de 0,5 B bien ajustado, lo que sugiere que la destilación solo recuperó parcialmente el rendimiento tras la cirugía.
- Solo inglés: la ficha declara `language: en`; no hay evidencia de capacidades multilingües.
- Contexto de entrenamiento corto: `seq_len=512`; no se declara la longitud de contexto efectiva tras la cirugía.
- Sin RoPE en el módulo de atención lineal (`supports_rope: N/A`), lo que puede afectar a la generalización posicional más allá de la longitud vista.
- Pesos parciales: el repositorio solo contiene `attention_weights.safetensors`; es obligatorio cargar el modelo base Qwen/Qwen2.5-0.5B y aplicar la cirugía antes de cargar los pesos con `strict=False`.
- Dependencia de código externo: requiere la librería NeuralOps y el script `apply_qwen_attention_surgery`, no incluidos en el repositorio de Hugging Face.
- Riesgo de alucinación elevado por la baja calidad del ajuste; no apto para producción sin una evaluación adicional.
- Licencia MIT en el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al redistribuir.
- Benchmark no verificado: la perplexity declarada tiene `verified: false`.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-linear-decay-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai (enlace truncado en la model card)
