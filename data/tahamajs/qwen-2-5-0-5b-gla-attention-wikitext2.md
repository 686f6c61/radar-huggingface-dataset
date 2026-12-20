# tahamajs/qwen-2.5-0.5b-gla-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-gla-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una cirugía de atención (*attention surgery*) para sustituir 18 de las 24 capas de atención softmax GQA nativas por el operador `gla_attention` (Gated Linear Attention, familia `linear`) de la librería NeuralOps. El resultado es una topología híbrida 3:1 que combina capas de atención lineal subcuadrática con 6 capas ancla de atención GQA original intactas (índices 3, 7, 11, 15, 19 y 23).

El modelo se ha sometido después a una destilación de conocimiento en dos etapas sobre representaciones ocultas, utilizando el split de validación de WikiText-2 (`wikitext-2-raw-v1`) y una GPU NVIDIA GeForce RTX 3090 de 24 GB. El interés técnico reside en que documenta de forma explícita el coste de la cirugía: la perplejidad del estudiante tras el transplante y tras la destilación es de 400.580,78, frente a los 15,38 del profesor original, lo que indica que la sustitución de atención no ha logrado recuperar la calidad del modelo base en este régimen de entrenamiento.

Se trata, por tanto, de un artefacto de investigación sobre eficiencia de atención y no de un modelo listo para producción. Su valor es metodológico: sirve como referencia reproducible de cómo se comporta una topología híbrida lineal/softmax en un modelo causal compacto de 0,5B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `gla_attention` (Gated Linear Attention, backend FLA) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parámetros totales | 519.096.508 (según metadatos del Hub); modelo base declarado con 494M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512 en WikiText-2) |
| Tipos de cuantización | No disponible (pesos empaquetados en FP16 completo, 990,14 MB, más adaptador) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal con 24 capas de decoder, dimensión oculta D=896, 14 cabezas de consulta y 2 cabezas KV (GQA), con dimensión por cabeza d_h=64 y RoPE con theta=1.000.000. Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `gla_attention` envuelto en un `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de recuperación contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 mediante el adaptador y una única `o_proj` sin proyecciones de salida duplicadas.

El operador `GLAttention` implementa una recurrencia de atención lineal con compuerta: S_t = exp(g_t) · S_{t-1} + (K_t / sqrt(d))^T @ V_t y O_t = Q_t @ S_t, con g_t = logsigmoid(gate_logits / tau) ≤ 0. El despacho de kernels es de tres niveles (CUDA / Triton / PyTorch) y soporta causalidad autorregresiva.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre representaciones ocultas, con caché offline de representaciones del profesor (0 MB de VRAM de profesor en GPU) y serialización determinista de pesos. La etapa 1 (30 % del presupuesto, 6 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 GradScaler, minimizando MSE por capa más 0.25·(1 − cos(h_s, h_t)). La etapa 2 (70 % del presupuesto, 11 pasos) aplica destilación extremo a extremo con la pérdida ajustada MSE + 0.50·(1 − cos(h_s, h_t)) a lr=6.0e-5. El dataset utilizado es WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con batch_size=8, grad_accum=4 y longitud de secuencia 512.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con pipeline `text-generation`.
- Conversación multi-turno declarada en las etiquetas del Hub (`conversational`).
- Atención lineal subcuadrática en el 75 % de las capas, con coste de secuencia potencialmente menor que la atención softmax completa.
- Soporte de RoPE gestionado por adaptador (theta=1.000.000) y de GQA mediante expansión de cabezas KV.
- Capacidad de razonamiento, código o matemáticas: no disponible como capacidad verificada; el modelo no ha recuperado el rendimiento del profesor y no hay evaluaciones publicadas al respecto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se declara inglés.

## Casos de uso

- Investigación en atención lineal y cirugía de atención: el checkpoint permite reproducir el protocolo `hybrid_3_1` de NeuralOps sobre Qwen2.5-0.5B y medir el impacto de sustituir capas softmax por GLA en un modelo compacto, usando la perplejidad en WikiText-2 como métrica de referencia.
- Desarrollo y depuración de la librería NeuralOps: sirve como caso de prueba real del `ATTENTION_REGISTRY`, del `QwenAttentionAdapter` y del despacho de kernels CUDA/Triton/PyTorch en un modelo de 0,5B.
- Validación de pipelines de destilación con caché offline de representaciones: el modelo documenta un flujo de destilación en dos etapas con 0 MB de VRAM de profesor, replicable en GPUs de consumo como la RTX 3090.
- Benchmarking de eficiencia de atención: permite comparar latencia y uso de memoria de la topología híbrida frente al Qwen2.5-0.5B original en secuencias de 512 tokens o superiores, siempre que se mida el coste computacional y no la calidad.
- Estudio de colapso tras transplante de pesos: el salto de perplejidad de 15,38 a 400.580,78 lo convierte en un caso de estudio útil sobre inicialización de proyecciones y alineación de subespacios en modelos pequeños.
- Docencia y experimentación académica: por su licencia MIT, su tamaño reducido (1,2 GB de repo) y su trazabilidad completa, es adecuado para prácticas de cirugía de arquitecturas y destilación en entornos con una sola GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, medidos en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512 (batch_size=8, grad_accum=4) sobre una NVIDIA GeForce RTX 3090 de 24 GB:

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras cirugía (pre-KD) | 400.580,78 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante destilado (post-KD) | 400.580,78 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | +0,00 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 0,00 % | Recuperación respecto al pico post-cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La métrica de perplejidad figura con `verified: false` en el `model-index`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,2 GB y los pesos FP16 completos 990,14 MB, por lo que la inferencia en FP16 requiere aproximadamente 1,5-2 GB de VRAM contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor entrenó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM de profesor gracias a la caché offline de representaciones.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes; también en GPUs integradas o Apple Silicon si se convierte a un formato de pesos compatible.
- Opciones de despliegue: la librería nativa es `neuralops`, con despacho de kernels CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el operador `gla_attention` no forma parte de las implementaciones estándar de esos runtimes, por lo que el despliegue requeriría el código de NeuralOps.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-gla-attention-wikitext2` | 519M (494M base) | No disponible (evaluado a 512) | 400.580,78 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (según el modelo base) | 15,38 (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face, ampliamente soportado |
| Alternativas de atención lineal de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es contra su propio profesor: el modelo híbrido no recupera la perplejidad del Qwen2.5-0.5B original, con una diferencia de más de cuatro órdenes de magnitud. No se dispone de datos de otros modelos con atención lineal del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-destilación (400.580,78) es órdenes de magnitud superior a la del profesor (15,38), y la destilación no produjo ninguna reducción (0,00 %). El modelo no es apto para generación de texto en producción.
- La métrica de perplejidad está marcada como no verificada (`verified: false`) en el `model-index`.
- Sesgos conocidos: no disponibles; no se han publicado evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinación: no evaluado, pero esperablemente alto dado el colapso de la perplejidad.
- Limitaciones de contexto e idioma: solo se declara inglés; no se especifica la longitud de contexto soportada tras la cirugía, y la evaluación se limita a secuencias de 512 tokens.
- Restricciones de licencia: el checkpoint se distribuye bajo MIT, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el repositorio original); conviene verificar el cumplimiento de ambas al redistribuir.
- Dependencia de la librería `neuralops`: el operador `gla_attention` y el adaptador no son estándar en transformers, vLLM ni llama.cpp, lo que limita la portabilidad y el despliegue.
- Caveat de producción: el checkpoint está pensado como artefacto de investigación sobre cirugía de atención; no debe usarse como sustituto del modelo base en aplicaciones reales.
- El protocolo de destilación es muy corto (6 + 11 pasos), lo que probablemente explica la ausencia de recuperación; cualquier uso posterior requeriría un entrenamiento mucho más extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-gla-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `gla_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/gla_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
