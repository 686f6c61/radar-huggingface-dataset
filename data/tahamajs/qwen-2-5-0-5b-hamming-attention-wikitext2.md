# tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2` es un checkpoint experimental de investigación derivado de `Qwen/Qwen2.5-0.5B`, publicado por el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo. El modelo aplica una "cirugía de atención" sobre el transformer original: sustituye 18 de las 24 capas de atención softmax GQA por el operador `HammingAttention` (familia sparse, complejidad subcuadrática), manteniendo 6 capas nativas como anclas de recuperación contextual (topología híbrida 3:1). Después se aplica una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`).

El propio autor lo etiqueta explícitamente como **resultado negativo / diagnóstico**: la perplejidad post-destilación es 144,38 frente a 15,38 del modelo profesor, una degradación de +129 PPL. No es, por tanto, un modelo para uso en producción, sino una pieza de telemetría empírica sobre qué ocurre al transplantar operadores de atención sparse en un LM causal compacto de 0,5B parámetros.

Su relevancia es metodológica: documenta de forma reproducible el protocolo de sustitución, la inicialización de pesos por herencia del `o_proj`, el esquema de destilación en dos fases y la magnitud del colapso inicial (PPL 392.424,85 antes de destilar), lo que sirve como referencia para quienes investigan atención subcuadrática y compresión de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atención híbrida: 18/24 capas con `HammingAttention` (sparse) + 6/24 capas con GQA softmax nativa (ratio 3:1) |
| Parametros totales | 535.364.728 (metadatos del Hub); el modelo base Qwen2.5-0.5B declara 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (evaluado a secuencia 512); el base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | inglés (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,3 GB; FP16 completo + adapter) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 capas de decoder, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV (GQA), dimensión por cabeza d_h=64 y RoPE con theta=1.000.000. Sobre esa base, NeuralOps aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `hamming_attention` envuelto en un `QwenAttentionAdapter`, mientras que [3, 7, 11, 15, 19, 23] conservan la atención softmax GQA preentrenada como anclas de enrutamiento global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `HammingAttention` soporta enmascarado causal, GQA y RoPE, y ofrece despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), con secuencia 512, batch 8 y acumulación de gradiente 4, sobre una NVIDIA GeForce RTX 3090 de 24 GB. La etapa 1 (30% del presupuesto, 109 pasos) congela el backbone y entrena solo módulos de atención y layernorm con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), AMP FP16 con GradScaler y pesos maestros FP32, minimizando MSE por capa más 0,25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 248 pasos) realiza destilación end-to-end de representaciones. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto causal autoregresiva en inglés, con soporte de enmascarado causal y RoPE.
- Compatibilidad con GQA mediante expansión de cabezas KV en las capas transplantadas.
- Atención sparse subcuadrática en 18 de 24 capas, con despacho CUDA/Triton/PyTorch.
- Capacidad de continuar el preentrenamiento o la destilación del checkpoint (pesos completos FP16 más adaptador).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- El rendimiento lingüístico efectivo está severamente degradado: la perplejidad de 144,38 indica una generación de texto de baja calidad.

## Casos de uso

- Investigación sobre atención sparse: el checkpoint sirve como punto de partida reproducible para estudiar por qué la sustitución de capas softmax por operadores Hamming colapsa la perplejidad, y para iterar sobre protocolos de destilación con presupuestos mayores.
- Ablación de topologías híbridas: permite comparar el ratio 3:1 (18/24 capas) frente a alternativas (2:1, 1:1, solo capas pares) midiendo PPL en WikiText-2 con el mismo pipeline.
- Benchmark de inicialización quirúrgica: documenta el salto de PPL de 392.424,85 antes de destilar a 144,38 después, útil para calibrar expectativas sobre herencia de pesos `q/k/v/o_proj`.
- Validación de kernels: el despacho en tres niveles (CUDA/Triton/PyTorch) permite verificar corrección numérica y throughput de `HammingAttention` frente a softmax en un LM real.
- Estudio de destilación de representaciones: el protocolo en dos fases (congelado de backbone y luego end-to-end) con objetivo MSE + coseno es replicable como receta base en modelos de menor tamaño.
- Docencia y divulgación: ejemplo didáctico de resultado negativo publicado con telemetría completa, útil para explicar por qué no toda sustitución de atención reduce coste sin coste de calidad.
- No es adecuado para generación de texto en producción, atención al cliente, código, matemáticas ni tareas de razonamiento, dado el nivel de degradación.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card), medidos en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch 8, grad_accum 4, sobre RTX 3090 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Teacher baseline (`Qwen/Qwen2.5-0.5B`) | 15,38 | Perplejidad causal GQA softmax de referencia |
| Pre-KD zero-shot student PPL | 392.424,85 | Inmediatamente después del transplante de 18/24 capas |
| Post-KD distilled student PPL | 144,38 | Tras destilación de representaciones en dos etapas |
| Degradación frente al teacher | +129,00 PPL | Resultado negativo / sub-destilado |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB declarados) más overhead de activaciones y caché KV; el entrenamiento se realizó en una RTX 3090 de 24 GB con batch 8 y secuencia 512.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16; RTX 3090, RTX 4090, A100 o H100 para experimentos de destilación o evaluación a secuencias más largas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 4GB, RTX 3050, RTX 3060, RTX 4060, RTX 4090). En cuantización de 4 bits podría caber en GPUs de 2 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: el repositorio usa la librería `neuralops`, no transformers estándar, por lo que vLLM, llama.cpp, Ollama o TGI no funcionan directamente sin conversión previa del operador `HammingAttention` a una implementación soportada. El despacho PyTorch de tres niveles permite ejecución en CPU/GPU sin kernels personalizados.
- Latencia y throughput: no disponibles en la información proporcionada. La motivación del operador es reducir el coste cuadrático de la atención, pero no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2` | 535M (494M base) | no disponible (evaluado a 512) | 144,38 | MIT | Hugging Face (176 descargas) |
| `Qwen/Qwen2.5-0.5B` (teacher) | 494M | 32.768 tokens | 15,38 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa directa con el profesor es la más informativa: mismo tamaño y misma arquitectura base, pero una perplejidad 9,4 veces mayor en el modelo quirúrgico. Frente a otras alternativas de ~0,5B (SmolLM2-360M, Llama-3.2-1B, Gemma-2-2B), no se dispone de datos de benchmarks en la información proporcionada para establecer comparación cuantitativa.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: PPL 144,38 frente a 15,38 del profesor. La calidad de generación es muy baja y el modelo no debe usarse en producción.
- Sub-destilado: solo 109 + 248 pasos de destilación sobre WikiText-2; el presupuesto de entrenamiento es insuficiente para recuperar el comportamiento del profesor.
- Sesgos: al derivar de Qwen2.5-0.5B y entrenarse solo en WikiText-2 (inglés enciclopédico), hereda los sesgos del base y añade un sesgo de dominio hacia texto tipo Wikipedia.
- Riesgo de alucinación: elevado, agravado por la degradación de la atención sparse en 18 de 24 capas.
- Limitaciones de idioma: la model card declara únicamente inglés; no hay evaluación multilingüe.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B está bajo Apache 2.0, cuyos términos deben respetarse en la redistribución.
- Caveat de despliegue: requiere la librería `neuralops` y el operador `HammingAttention`; no es compatible de forma directa con stacks estándar (vLLM, llama.cpp, TGI) sin portar el operador.
- El checkpoint se publica con pesos FP16 completos más adaptador; no hay versiones cuantizadas oficiales.
- Fecha de creación y actualización en el Hub (2026) y métricas marcadas como `verified: false` en el model-index: los resultados no están verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `HammingAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
