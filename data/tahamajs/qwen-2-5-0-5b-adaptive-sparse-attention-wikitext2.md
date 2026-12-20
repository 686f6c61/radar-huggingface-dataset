# tahamajs/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2` es un checkpoint experimental de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `AdaptiveSparseAttention` de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA softmax original de Qwen2. El resultado es un modelo híbrido 3:1 (75 % atención dispersa adaptativa, 25 % atención GQA nativa) que conserva la arquitectura base de 494 millones de parámetros, 24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 cabezas KV.

El propósito del modelo no es ofrecer una alternativa lista para producción a Qwen2.5-0.5B, sino servir como banco de pruebas reproducible de "atención quirúrgica" (*attention surgery*) y destilación de representaciones ocultas sobre un modelo causal compacto. Tras el trasplante, la perplejidad en WikiText-2 se dispara a 244 977,47 y, después de una destilación en dos etapas, baja a 2738,78, lo que supone una reducción relativa del 98,88 % pero sigue estando muy lejos del baseline del profesor (15,38).

Es relevante ahora porque documenta de forma abierta y medible el coste real de reemplazar atención softmax por atención dispersa en modelos pequeños, un área activa de investigación en eficiencia de inferencia y en arquitecturas subcuadráticas. La licencia MIT y el formato de pesos abierto facilitan la reproducción del experimento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 18/24 capas con `AdaptiveSparseAttention` y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parámetros totales | 494 M (heredados de Qwen2.5-0.5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la evaluación se hizo a longitud de secuencia 512) |
| Tipos de cuantización | no disponible (pesos publicados en FP16 completo, 1021,32 MB, más adaptador) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (FP16 completo + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1 000 000) y aplica una cirugía determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `adaptive_sparse_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de recuperación global. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida sin duplicar.

El operador `AdaptiveSparseAttention` implementa atención dispersa adaptativa con top-k dinámico y umbral, adaptadores LoRA, extracción de pesos multiarquitectura, RoPE, máscara causal/bidireccional e inyección segura, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch). El entrenamiento posterior es una destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), realizada con la arquitectura de caché offline de NeuralOps en una RTX 3090 de 24 GB y 0 MB de VRAM del profesor. La etapa 1 congela el backbone y entrena solo módulos de atención y layer norms (30 % del presupuesto, 79 pasos), con pesos maestros en FP32 y AMP FP16 con `GradScaler`. La información disponible se interrumpe en ese punto, por lo que no se detallan la etapa 2 ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con soporte de máscara causal y RoPE.
- Atención dispersa adaptativa con selección dinámica top-k y umbral por capa en 18 de las 24 capas.
- Compatibilidad con Grouped-Query Attention (GQA) en las capas ancla y en el adaptador de atención.
- Soporte de conversación y pipeline `text-generation` según los metadatos del repositorio.
- Capacidad de destilación de representaciones ocultas verificada empíricamente en WikiText-2.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- El modelo no incluye etiquetas think ni modo de pensamiento explícito.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite medir el impacto de sustituir atención softmax por atención dispersa adaptativa en un modelo de 0,5 B con un baseline conocido (PPL 15,38 del profesor), útil para comparar variantes de operadores de atención.
- Reproducción de experimentos de destilación: la telemetría publicada (PPL 244 977,47 tras el trasplante y 2738,78 tras la destilación) sirve como referencia para validar pipelines de destilación de representaciones ocultas en GPUs de consumo.
- Estudio de layouts híbridos: el ratio 3:1 entre capas dispersas y capas GQA nativas permite analizar qué capas son críticas para la recuperación de contexto global y cuáles toleran atención aproximada.
- Benchmarking de kernels: al despachar kernels CUDA, Triton y PyTorch en tres niveles, el modelo es adecuado para medir latencia y throughput de cada backend en una RTX 3090 u otra GPU consumer.
- Desarrollo de la librería NeuralOps: sirve como caso de prueba de integración de `AdaptiveSparseAttention`, `QwenAttentionAdapter` y las utilidades de cirugía de atención del repositorio.
- Docencia y formación técnica: ejemplo reproducible de cómo un trasplante de atención degrada la perplejidad en varios órdenes de magnitud y cómo la destilación recupera solo una fracción de la calidad original.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Baseline GQA softmax causal |
| Perplejidad del estudiante tras trasplante (zero-shot) | 244 977,47 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 2738,78 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -242 238,69 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 98,88 % | Recuperación desde el pico post-cirugía |

Evaluación sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación) a longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,4 GB y los pesos en FP16 pesan 1021,32 MB, por lo que la inferencia en FP16 requiere aproximadamente 1,5-2 GB de VRAM incluyendo overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16; el autor realizó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria compartida, siempre que la librería `neuralops` y sus kernels estén disponibles.
- Opciones de despliegue: la model card solo documenta la librería `neuralops`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la presencia de kernels CUDA/Triton y del operador `AdaptiveSparseAttention` sugiere que la portabilidad a esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2` | 494 M | no disponible | 2738,78 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | no disponible | 15,38 | licencia Qwen2.5 (no MIT) | Hugging Face, transformers |
| Otros modelos de 0,5 B con atención dispersa | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el profesor es la más informativa: mismo tamaño y misma arquitectura base, pero una diferencia de perplejidad de más de dos órdenes de magnitud tras la cirugía y destilación. No se dispone de datos de benchmarks de otros modelos de atención dispersa comparables en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad post-destilación (2738,78) es 178 veces superior a la del profesor (15,38), por lo que el modelo no es apto para uso en producción como generador de texto.
- Los resultados de benchmark están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- La evaluación se limita a WikiText-2 en inglés a longitud de secuencia 512; no hay datos de otros idiomas, tareas ni longitudes de contexto.
- La longitud de contexto soportada no está documentada; el uso de atención dispersa adaptativa puede degradar la recuperación de contexto largo.
- El modelo depende de la librería `neuralops` y de kernels CUDA/Triton propios, lo que reduce la portabilidad frente a checkpoints estándar de `transformers`.
- La destilación se realizó en una única GPU consumer con un presupuesto de pasos limitado (79 pasos en la etapa 1), lo que puede explicar la brecha de calidad restante.
- Aunque la licencia es MIT, el modelo deriva de `Qwen/Qwen2.5-0.5B`, cuyos términos originales conviene revisar antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de seguridad; dado el nivel de perplejidad, la probabilidad de salidas incoherentes es alta.
- No se documentan capacidades de tool calling, agentes ni multilingüismo más allá del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/adaptive_sparse_attention.py
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
