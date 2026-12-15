# tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2` es un checkpoint experimental de Qwen/Qwen2.5-0.5B en el que el autor (tahamajs, proyecto NeuralOps) ha sustituido 18 de las 24 capas de atención del transformer original por el operador `CompressedAttentionLayer`, una atención multi-cabeza comprimida mediante SVD truncado. El objetivo es reducir la complejidad cuadrática de la atención en un modelo causal pequeño manteniendo la capacidad de recuperación de contexto.

Tras la cirugía de atención, el modelo se destiló en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`) para recuperar el rendimiento perdido: la perplejidad pasó de 340.984,77 en cero-shot a 95,76 tras la destilación, frente a 15,38 del modelo profesor original. Es, por tanto, una pieza de investigación sobre atención subcuadrática y cirugía de capas, no un modelo listo para producción.

Su relevancia radica en que documenta de forma reproducible una topología híbrida 3:1 (75% de capas con atención comprimida, 25% con GQA nativa de Qwen2) y publica telemetría completa de destilación, lo que lo convierte en una referencia útil para quienes experimentan con operadores de atención alternativos en modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con topología híbrida: 18/24 capas con `CompressedAttentionLayer` (SVD truncado) y 6/24 con GQA softmax nativa |
| Parametros totales | 501.827.200 (metadatos del Hub); 494M según la model card para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 957,20 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B: 24 capas de decoder, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV (GQA) y dimensión por cabeza de 64, con RoPE (theta = 1.000.000). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `compressed_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta enmascarado causal, GQA y RoPE, y despacha kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento posterior es una destilación de representaciones ocultas en dos etapas ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 76 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0), pesos maestros en FP32 con AMP FP16 y objetivo MSE por capa más 0.25·(1 − coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70% del presupuesto) realiza destilación de representaciones extremo a extremo; el detalle del protocolo queda truncado en la información disponible.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada de Qwen2.5-0.5B.
- Atención causal con soporte de GQA y RoPE, con enmascarado autoregresivo.
- Operador de atención comprimida por SVD truncado con despacho de kernels CUDA / Triton / PyTorch.
- Capacidad de recuperación de contexto global gracias a las 6 capas GQA nativas conservadas como anclas.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.
- Capacidades multilingües: no documentadas (la model card declara únicamente inglés).

## Casos de uso

- Investigación en atención subcuadrática: punto de partida reproducible para medir el impacto de sustituir atención softmax por atención comprimida por SVD en un modelo causal de 0,5B, con telemetría de perplejidad antes y después de la destilación.
- Estudio de topologías híbridas: la ratio 3:1 (18 capas comprimidas / 6 nativas) permite comparar configuraciones alternativas de cirugía de capas y analizar qué capas requieren atención exacta para mantener la recuperación de contexto.
- Destilación de representaciones con presupuesto de VRAM reducido: el protocolo de caché offline del profesor permite reproducir la destilación en una única GPU consumer de 24 GB, útil como plantilla para otros experimentos de knowledge distillation.
- Evaluación de operadores en la librería NeuralOps: el checkpoint sirve como caso de prueba de `CompressedAttentionLayer` y del adaptador `QwenAttentionAdapter` dentro del ecosistema NeuralOps.
- Docencia y formación técnica: ejemplo completo y verificable de cirugía de atención, incluyendo el colapso en cero-shot (perplejidad 340.984,77) y su recuperación mediante destilación (95,76).
- Prototipado de modelos compactos en inglés: para tareas de generación de texto de baja exigencia donde el tamaño de 0,5B y la licencia MIT son suficientes, aunque con la advertencia de la brecha de perplejidad frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size 8, grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante en cero-shot (pre-KD) | 340.984,77 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 95,76 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | -340.889,02 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,97% | Recuperación desde el pico post-cirugía |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (957,20 MB) más el adaptador y las cachés KV; el modelo base de 0,5B cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; una RTX 3090 (24 GB) es la hardware usada por el autor para la destilación, no necesaria para inferencia.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil con 4 GB o más.
- Opciones de despliegue: la librería declarada es `neuralops` (no estándar); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible, y el operador `CompressedAttentionLayer` requeriría kernels CUDA/Triton o la implementación PyTorch de NeuralOps.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| qwen-2.5-0.5b-compressed-attention-wikitext2 | 501,8M | No disponible (evaluado a 512) | 95,76 (post-KD, no verificado) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (modelo base) | 494M | 32.768 tokens (según Qwen2.5) | 15,38 (referencia del autor) | Apache 2.0 (según Qwen2.5) | Hugging Face, ecosistema estándar (transformers, vLLM, llama.cpp) |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens (según Qwen2.5) | No disponible en esta ficha | Apache 2.0 (según Qwen2.5) | Hugging Face, ecosistema estándar |

La comparativa directa con el modelo base muestra una brecha de perplejidad de 95,76 frente a 15,38 (unas 6,2 veces mayor) tras la cirugía y destilación, lo que sitúa a este checkpoint como una variante experimental de eficiencia, no como un reemplazo del modelo original.

## Limitaciones y advertencias

- Brecha de calidad significativa frente al modelo base: perplejidad 95,76 frente a 15,38 en WikiText-2, incluso después de la destilación.
- El resultado de perplejidad está marcado como `verified: false` en el model-index; no ha sido verificado de forma independiente.
- La destilación se realizó exclusivamente sobre WikiText-2, un corpus enciclopédico en inglés; el rendimiento fuera de ese dominio no está evaluado.
- El modelo solo declara inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto efectiva no está documentada; la evaluación se limita a secuencias de 512 tokens.
- Requiere la librería `neuralops` y el operador `CompressedAttentionLayer`; la interoperabilidad con stacks estándar (transformers, vLLM, llama.cpp) no está garantizada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un modelo de 0,5B destilado sobre un corpus limitado, cabe esperar un comportamiento frágil en generación abierta.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación de Qwen2.5) que conviene revisar antes de redistribuir.
- El protocolo de destilación de la etapa 2 aparece truncado en la model card disponible; no se puede reproducir completamente con la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `CompressedAttentionLayer`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
