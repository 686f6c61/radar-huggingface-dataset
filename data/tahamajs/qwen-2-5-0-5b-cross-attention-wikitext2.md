# tahamajs/qwen-2.5-0.5b-cross-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-cross-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `cross_attention` de la librería NeuralOps, con un esquema híbrido 3:1 que conserva 6 capas nativas de Grouped-Query Attention (GQA) como anclas de recuperación contextual. Tras la cirugía, el modelo se sometió a una destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`).

El objetivo es doble: por un lado, explorar topologías de atención subcuadrática en modelos causales compactos de 494 millones de parámetros; por otro, demostrar que una cirugía de atención agresiva puede recuperarse mediante destilación de conocimiento sin reentrenar el backbone completo. El resultado reportado por el autor es una perplejidad de 97,96 en la partición de validación de WikiText-2, frente a la línea base del profesor (15,38) y a la perplejidad inmediata tras la cirugía sin destilar (813.457,09).

Es relevante como pieza de investigación sobre eficiencia de atención y como ejemplo reproducible de "attention surgery" con pesos en FP16 completos (1021,34 MB) más un adaptador. No obstante, la brecha de perplejidad respecto al modelo base (más de 6 veces) indica que se trata de un artefacto de laboratorio, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con topología híbrida `hybrid_3_1`: 18/24 capas con operador `cross_attention` (NeuralOps) y 6/24 capas con GQA nativa |
| Parametros totales | 494M (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se realizó a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,34 MB, más adaptador) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; el resto no disponible) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1021,34 MB) + adaptador; librería `neuralops` |
| Dimensiones internas | D=896, H_q=14, H_kv=2, d_h=64, 24 capas |
| RoPE | Theta = 1.000.000, gestionado por adaptador |
| Dispatch de kernels | 3 niveles: CUDA / Triton / PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 bloques decoder, D=896, 14 cabezas de query, 2 cabezas KV con GQA, dimensión de cabeza 64). La cirugía reemplaza las capas de índice `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por el operador `cross_attention` de NeuralOps envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` mantienen la atención GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida sin duplicados.

La destilación se realizó en dos etapas sobre WikiText-2, con caché offline de representaciones y 0 MB de VRAM del profesor en GPU (ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB). La etapa 1 (30% del presupuesto, 130 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) minimizando MSE por capa más 0,25·(1 − coseno). La etapa 2 (70% del presupuesto, 296 pasos) aplica destilación end-to-end de representaciones con el término coseno elevado a 0,50 y lr=6 (el valor queda truncado en la model card). Se usaron pesos maestros FP32 con AMP FP16 y `GradScaler`.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Soporte de atención causal con GQA en las 6 capas ancla y de atención cruzada (query desde `hidden_states`, K/V desde contexto) en las 18 capas transplantadas.
- Dispatch de kernels en tres niveles (CUDA, Triton, PyTorch) para el operador `cross_attention`.
- Capacidad de conversación y generación de texto según el pipeline declarado (`text-generation`), aunque la calidad está degradada respecto al base.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.

## Casos de uso

- Investigación sobre atención subcuadrática: sirve como banco de pruebas reproducible para medir el impacto de sustituir capas de atención softmax por operadores lineales o de atención cruzada en modelos de 0,5B, comparando perplejidad antes y después de la destilación.
- Estudio de "attention surgery" y destilación de representaciones: permite replicar el protocolo de dos etapas (alineamiento de subespacio con backbone congelado y destilación end-to-end) sobre WikiText-2 con hardware consumer (RTX 3090).
- Evaluación de topologías híbridas: útil para analizar empíricamente la ratio óptima entre capas transplantadas y capas ancla GQA (aquí 3:1) en modelos compactos.
- Docencia y experimentación en eficiencia de transformers: ejemplo práctico de cómo una cirugía agresiva colapsa la perplejidad (813.457,09) y cómo la destilación recupera parte del rendimiento (97,96).
- Benchmarking de kernels CUDA/Triton/PyTorch: el dispatch de tres niveles del operador `cross_attention` permite comparar rendimiento de implementaciones en distintas rutas de ejecución.
- Prototipado de pipelines de generación de texto con la librería NeuralOps: como checkpoint de referencia para validar integraciones de la librería antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad WikiText-2 (validación, seq len 512) tras destilación | 97,96 | Métrica principal reportada |
| Perplejidad del profesor (Qwen2.5-0.5B, GQA softmax) | 15,38 | Línea base de referencia |
| Perplejidad zero-shot tras cirugía (sin destilar) | 813.457,09 | Inmediatamente tras transplantar 18/24 capas |
| Delta absoluto de perplejidad | −813.359,13 | Cambio logrado por destilación |
| Reducción relativa de perplejidad | 99,99% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 1,0 GB (1021,34 MB) más el adaptador; con overhead de activaciones y KV cache, el modelo cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; la destilación se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: la model card declara la librería `neuralops`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. El operador `cross_attention` requiere los kernels CUDA/Triton de NeuralOps, por lo que el despliegue estándar con formatos GGUF no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-cross-attention-wikitext2` | 494M | No disponible (base: 32.768) | 97,96 (validación, seq 512) | MIT | Hugging Face, librería NeuralOps |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 (validación, seq 512) | Qwen (Apache 2.0 para 0.5B según el modelo base) | Hugging Face, amplio soporte (transformers, GGUF, vLLM) |
| Otros derivados de Qwen2.5-0.5B | 494M | 32.768 | No disponible | Variable | Hugging Face |

La comparativa directa con el profesor muestra una degradación de perplejidad de aproximadamente 6,4× (97,96 frente a 15,38) tras la cirugía y destilación. No se dispone de datos de otros modelos con topologías de atención alternativas en la información proporcionada.

## Limitaciones y advertencias

- Degradación sustancial de calidad: la perplejidad de 97,96 es más de seis veces la del modelo base (15,38), lo que indica una pérdida notable de fluidez y coherencia en la generación.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: elevado en comparación con el modelo base debido a la degradación de la perplejidad; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo se declara inglés; la evaluación se realizó con secuencias de 512 tokens y no hay datos sobre el comportamiento a contextos largos.
- Restricciones de licencia: el checkpoint se publica bajo MIT, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse para uso comercial; la model card enlaza la licencia MIT del repositorio NeuralOps.
- Dependencia de la librería NeuralOps: el operador `cross_attention` y el adaptador requieren esta librería y sus kernels CUDA/Triton, lo que limita la portabilidad frente a formatos estándar como GGUF o safetensors puros.
- Artefacto de investigación: el modelo está orientado a experimentación sobre atención y destilación, no a despliegue en producción.
- Métricas no verificadas: la perplejidad de 97,96 está marcada como `verified: false` en el `model-index`.
- Datos incompletos: la model card queda truncada en el hiperparámetro de learning rate de la etapa 2 (lr=6), y no se documentan detalles del adaptador ni del proceso de serialización.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-cross-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `cross_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/cross_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
