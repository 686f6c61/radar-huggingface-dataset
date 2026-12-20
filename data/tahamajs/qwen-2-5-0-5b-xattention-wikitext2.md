# tahamajs/qwen-2.5-0.5b-xattention-wikitext2

## Resumen

`qwen-2.5-0.5b-xattention-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` (Hoosha AI / NeuralOps) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de su decodificador por el módulo `xattention`, una atención block-sparse con enrutamiento coarse-to-fine implementada en la librería NeuralOps. El modelo no es un modelo base nuevo: es un ejercicio de "attention surgery" en el que 18 de las 24 capas del transformer se reemplazan por `xattention` con un patrón híbrido 3:1, conservando 6 capas de atención cuadrática completa como anclas en los índices 3, 7, 11, 15, 19 y 23.

El entrenamiento posterior consiste en una destilación de conocimiento en dos fases (alineamiento con backbone congelado y destilación multi-capa de representaciones) sobre el split de validación de WikiText-2, con 475 pasos de optimización y 180,3 segundos de cómputo total en una GPU con 12,5 GB de VRAM pico. El resultado declarado es una perplejidad de validación de 25732,97, un valor muy alejado de lo que produce el modelo base, lo que indica que el checkpoint debe tratarse como un artefacto de investigación sobre atención subcuadrática y no como un modelo listo para producción.

Su relevancia es acotada pero clara: sirve como referencia reproducible de cómo se aplica una cirugía de atención modular sobre un transformer pequeño y de qué métricas de telemetría se registran durante el proceso. El repositorio pesa 0,1 GB y solo contiene los pesos de atención (`attention_weights.safetensors`, 86,28 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 con atención `xattention` (block-sparse, enrutamiento coarse-to-fine) en 18/24 capas y atención cuadrática completa en 6/24 capas (patrón `hybrid_3_1`) |
| Parametros totales | No disponible (modelo base `Qwen/Qwen2.5-0.5B`, ~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 86,28 MB) |
| Libreria | `neuralops` |
| Modelo base | `Qwen/Qwen2.5-0.5B` |
| Cabezas de atencion | 14 query heads, 2 KV heads (GQA), `head_dim=64`, `hidden_size=896` |
| Top-k de bloques | 64 |

## Arquitectura y entrenamiento

El módulo `XAttention` implementa atención block-sparse con enrutamiento coarse-to-fine: proyecta Q, K y V (con LoRA), aplica RoPE con recorte por `past_len`, concatena la KV-cache y, cuando `N_k` es pequeño o `keep_ratio == 1`, ejecuta atención densa; en caso contrario realiza un enrutamiento grueso a nivel de bloque, selecciona los top-k bloques y aplica atención fina dentro de los bloques elegidos, con aceleración opcional mediante kernel Triton. Soporta causalidad, bidireccionalidad, cross-attention, GQA nativo y RoPE.

La cirugía se aplica mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` con expansión automática 7x de cabezas KV cuando es necesario y respeta el contrato de bypass de `o_proj` único. El patrón `hybrid_3_1` intercala tres capas `xattention` por cada capa cuadrática de ancla. La destilación se divide en dos etapas: Stage 1 (alineamiento con backbone congelado, 138 pasos, 54,1 s) con `lm_head` bypassado y pérdida MSE + coseno sobre estados ocultos por capa (peso 0,25); Stage 2 (destilación multi-capa de representaciones, 337 pasos, 125,9 s) con la misma pérdida y peso 0,50. En total, 475 pasos, 180,3 s, `seq_len=512`, `grad_accum=4`, `topk=64`, con autocast FP16 y parámetros maestros del estudiante en FP32.

## Capacidades

- Generación de texto autoregresiva causal, heredada de la interfaz `Qwen2ForCausalLM` del modelo base.
- Atención subcuadrática con selección de bloques top-k, pensada para reducir el coste computacional en secuencias largas.
- Soporte nativo de GQA, RoPE, atención causal, bidireccional y cross-attention a nivel de módulo.
- Entrenamiento y evaluación en inglés sobre WikiText-2; no hay evidencia de capacidades multilingües en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite reproducir la cirugía `hybrid_3_1` y comparar la perplejidad de `xattention` frente a atención cuadrática completa en un modelo pequeño y barato de entrenar.
- Banco de pruebas de kernels Triton: al incluir una ruta opcional de aceleración por kernel Triton, sirve para validar corrección numérica y rendimiento de kernels block-sparse en GPU consumer.
- Estudio de destilación de conocimiento: la telemetría de dos etapas (MSE + coseno por capa, con pesos 0,25 y 0,50) es un caso documentado para analizar cómo se recupera (o no) la calidad tras una cirugía agresiva.
- Docencia y demostraciones de "attention surgery": el código de carga con `apply_qwen_attention_surgery` y `load_surgeried_model` permite mostrar en clase cómo se sustituye un módulo de atención sin reentrenar desde cero.
- Evaluación de pipelines de carga modular: el repositorio sirve para probar la API `neuralops.hub.load_surgeried_model` y el contrato de pesos parciales con `strict=False`.
- Referencia negativa en benchmarks de perplejidad: con PPL 25732,97 frente a 149,25 pre-KD, es un caso útil para ilustrar fallos de convergencia en destilación con backbone congelado y `lm_head` bypassado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (Causal LM) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 25732,97 |

Telemetría interna del entrenamiento declarada por el autor:

| Metrica / Etapa | Valor | Notas |
|---|---:|---|
| PPL causal pre-KD (Stage 0) | 149,25 | Baseline zero-shot tras la cirugía |
| PPL causal post-KD | 25732,97 | Perplejidad final de validación |
| Delta de perplejidad | +25583,72 | Un delta negativo indicaría recuperación |
| Stage 1 (alineamiento con backbone congelado) | 138 pasos (54,1 s) | `lm_head` bypassado; MSE + coseno por capa (0,25) |
| Stage 2 (destilación multi-capa) | 337 pasos (125,9 s) | MSE + coseno por capa (0,50) |
| Pasos / tiempo totales | 475 pasos / 180,3 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 12476 MB | Autocast FP16 con parámetros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene ~0,5B parámetros y el repositorio solo aporta 86,28 MB de pesos de atención, por lo que la inferencia en FP16 del modelo completo debería caber holgadamente en GPUs consumer de 8 GB o menos.
- VRAM pico durante el entrenamiento declarado: 12476 MB (autocast FP16 con maestro FP32).
- GPU recomendadas: no disponibles en la documentación; el entrenamiento cabe en una GPU de 16 GB (por ejemplo, RTX 4080/4090 o A4000). Para inferencia, cualquier GPU con al menos 8 GB es suficiente en la práctica.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `load_file` de `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el módulo `xattention` es una implementación personalizada fuera de los backends estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-xattention-wikitext2` | ~0,5B (base Qwen2.5-0.5B) | No disponible | 25732,97 (declarado) | MIT | Hugging Face, pesos parciales (86,28 MB) |
| `Qwen/Qwen2.5-0.5B` | 0,49B | 32K (según model card oficial) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, pesos completos |
| Otros checkpoints del "Attention Zoo" de NeuralOps | No disponible | No disponible | No disponible | MIT | No disponible en la información proporcionada |

La comparación directa con el modelo base no es posible en términos de perplejidad porque no se ha proporcionado el dato oficial de `Qwen2.5-0.5B` en WikiText-2. La diferencia de licencia (MIT frente a Apache 2.0) y el hecho de que este repositorio solo distribuya pesos de atención, no el modelo completo, son las diferencias prácticas más relevantes.

## Limitaciones y advertencias

- Perplejidad extremadamente alta (25732,97) frente al baseline pre-KD (149,25): el proceso de destilación empeoró la calidad en lugar de recuperarla, por lo que el modelo no es apto para generación de texto de calidad en producción.
- El repositorio contiene únicamente `attention_weights.safetensors`; es obligatorio descargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía con `apply_qwen_attention_surgery` antes de cargar los pesos con `strict=False`.
- Dependencia de la librería `neuralops` y de scripts del repositorio `tahamajs/NeuralOps` (por ejemplo, `scripts.benchmarks.qwen_zoo_train_mix`), lo que limita la portabilidad a backends estándar como vLLM, llama.cpp u Ollama.
- Solo se documenta inglés (`en`) y evaluación en WikiText-2; no hay evidencia de capacidades multilingües ni de robustez fuera de ese dominio.
- No se documentan datos de sesgo, alucinación ni evaluación de seguridad; al tratarse de un artefacto de investigación, estos riesgos no están caracterizados.
- La licencia MIT permite uso comercial, pero el modelo base `Qwen/Qwen2.5-0.5B` está bajo Apache 2.0, por lo que conviene revisar ambas condiciones antes de cualquier despliegue.
- Los resultados de benchmarks están marcados como `verified: false` en el `model-index`; no han sido validados de forma independiente.
- El tamaño de contexto efectivo no está documentado; el entrenamiento se realizó con `seq_len=512`, por lo que no hay garantía de comportamiento correcto con secuencias más largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-xattention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
