# tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2

## Resumen

Este repositorio contiene un checkpoint derivado de Qwen/Qwen2.5-0.5B en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `block_transformer_hiba` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo, una iniciativa de investigación sobre atención subcuadrática aplicada a modelos compactos.

El modelo resuelve un problema de investigación concreto: evaluar si es viable reemplazar atención softmax GQA por atención jerárquica por bloques (densa intra-bloque, top-k dispersa inter-bloque, con una única softmax combinada) en un modelo causal de 0,5B parámetros sin destruir su capacidad de modelado del lenguaje. El resultado es un estudiante destilado con perplejidad 399,26 en WikiText-2 frente a la línea base del profesor (15,38), lo que documenta tanto la viabilidad del transplante como la brecha residual de rendimiento.

Es relevante ahora porque explora atención subcuadrática en modelos pequeños con GQA y RoPE, un área activa de investigación, y porque publica telemetría completa del proceso de destilación (dos etapas, 124 + 287 pasos, entrenado en una única RTX 3090 de 24 GB). No obstante, se trata de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con 18/24 capas de atención sustituidas por `BlockTransformerHIBA` (hibrido 3:1); 6 capas conservan GQA softmax nativo |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M segun la model card para la base Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (segun la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen2.5-0.5B: 24 capas de decoder, dimension oculta D=896, 14 cabezas de consulta, 2 cabezas KV (GQA), dimensión por cabeza 64 y RoPE con theta=1.000.000. Sobre esa base se aplica una "cirugía" determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `block_transformer_hiba` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax original como anclas de enrutamiento global. El operador HIBA combina atención densa intra-bloque con atención dispersa top-k inter-bloque bajo una única softmax sobre la concatenación de puntuaciones. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una sola `o_proj` sin duplicar. El despacho de kernels es en tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2 (Salesforce/wikitext, wikitext-2-raw-v1), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones (0 MB de VRAM del profesor). La etapa 1 (30% del presupuesto, 124 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa más 0,25·(1 − coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70% del presupuesto, 287 pasos) realiza destilación de representaciones de extremo a extremo con un objetivo más estricto. La perplejidad del estudiante pasa de 114.801,79 en zero-shot tras el transplante a 399,26 tras la destilación, una reducción relativa del 99,65%.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Modelado de lenguaje y evaluación de perplejidad en WikiText-2.
- Soporte de GQA y RoPE mediante adaptador.
- Atención subcuadrática jerárquica por bloques en 18 de las 24 capas.
- Capacidad conversacional declarada en los tags del Hub (`conversational`), heredada de la base Qwen2.5.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; no disponibles en la información proporcionada.

## Casos de uso

- Investigación en atención subcuadrática: el modelo sirve como banco de pruebas reproducible para medir el impacto de sustituir atención softmax por atención jerárquica por bloques en modelos de 0,5B, comparando directamente contra el profesor Qwen2.5-0.5B con la misma configuración de evaluación.
- Estudio de destilación de conocimiento: la telemetría publicada (dos etapas, 124 + 287 pasos, perplejidad pre y post-KD) permite reproducir y comparar protocolos de destilación de representaciones en hardware de consumo (una RTX 3090).
- Experimentos de ablación de topología híbrida: la disposición 3:1 (18 capas HIBA + 6 anclas GQA) es un punto de partida para estudiar ratios alternativos y su efecto en la recuperación de perplejidad.
- Evaluación de adaptadores de atención: el `QwenAttentionAdapter` con herencia de proyecciones y expansión de cabezas KV de 2 a 14 puede reutilizarse para transplantar otros operadores de la Attention Zoo sobre Qwen2.5.
- Docencia y formación: ejemplo práctico y documentado de cirugía de atención y destilación en un modelo pequeño que cabe en una GPU de consumo.
- Validación de pipelines de serialización determinista: el repositorio publica pesos FP16 completos más adaptador, útil para probar flujos de carga y verificación de checkpoints en la librería neuralops.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas lingüísticas reales: la perplejidad de 399,26 frente a 15,38 del profesor indica una degradación severa de la calidad del lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante zero-shot tras el transplante | 114.801,79 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación (Post-KD) | 399,26 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | −114.402,54 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,65% | Recuperación desde el pico zero-shot |

Evaluación en WikiText-2 (wikitext-2-raw-v1), split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 para los pesos (1021,18 MB declarados) más el adaptador y las cachés KV; el tamaño del repo es de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el autor entrenó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta (RTX 3060, RTX 4060, RTX 4090, etc.) con margen amplio en FP16.
- Opciones de despliegue: la librería declarada es `neuralops` (con despacho CUDA/Triton/PyTorch); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el operador `block_transformer_hiba` no es estándar en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2 | 535M (494M base) | No disponible | 399,26 (post-KD) | MIT | Hugging Face, librería neuralops |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens (según documentación de Qwen2.5) | 15,38 | Apache 2.0 (según Qwen2.5) | Hugging Face, ampliamente soportado |
| Alternativas de 0,5B con atención estándar (p. ej. SmolLM2-360M, Llama-3.2-1B) | 360M-1B | Variable | No disponible en esta información | Variable | Hugging Face |

La comparación directa relevante es contra el propio profesor Qwen2.5-0.5B: mismo tamaño de base, misma arquitectura subyacente, pero el estudiante sustituye el 75% de las capas de atención y pierde aproximadamente un orden de magnitud y media en perplejidad (399,26 frente a 15,38). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-destilación (399,26) es más de 25 veces la del profesor (15,38), lo que implica generación de texto poco fiable.
- Artefacto de investigación: el modelo no está pensado para uso en producción; su propósito es estudiar atención subcuadrática y protocolos de destilación.
- Dependencia de la librería `neuralops`: el operador `block_transformer_hiba` y el `QwenAttentionAdapter` no son estándar, por lo que la carga en motores convencionales (transformers, vLLM, llama.cpp) no está garantizada.
- Idioma: solo inglés según la model card; el campo de idiomas del Hub figura como no disponible.
- Contexto: no se documenta la longitud de contexto soportada; la evaluación se realizó a 512 tokens.
- Sesgos y alucinaciones: no se documentan análisis específicos; al heredar de Qwen2.5-0.5B y sufrir una destilación agresiva, es esperable un riesgo elevado de alucinación y de incoherencias.
- Licencia MIT: permite uso comercial, pero la idoneidad técnica del checkpoint para producción es cuestionable por su rendimiento.
- Métricas no verificadas: los resultados de perplejidad están marcados como `verified: false` en el model-index.
- Sin datos de cuantización ni de despliegue en motores de inferencia populares.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
