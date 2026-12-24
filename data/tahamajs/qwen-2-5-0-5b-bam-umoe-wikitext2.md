# tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 millones de parámetros, 24 capas, dimensión oculta 896, GQA con 14 cabezas de consulta y 2 de clave/valor, RoPE con theta 1.000.000) en el que 18 de las 24 capas de atención han sido sustituidas quirúrgicamente por el operador disperso `bam_umoe` (`BAMUMoEBlock`, mezcla unificada de expertos consciente de la activación) de la librería NeuralOps, manteniendo 6 capas con la atención GQA original de Qwen2. Después del trasplante, el modelo se sometió a una destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2.

El autor es `tahamajs` y el checkpoint forma parte de "Hoos AI — Attention Surgery Zoo", un banco de pruebas controlado que compara arquitecturas de atención alternativas sobre una misma base. No es un modelo pensado para uso general en producción, sino un artefacto de investigación para medir el coste y la recuperación de perplexity al intercambiar atención cuadrática por operadores subcuadráticos/dispersos en modelos causales pequeños.

Su relevancia radica en que documenta el colapso inicial del trasplante (perplexity cero-shot de 338.496,47) y la recuperación tras la destilación (perplexity de 80,85 en validación de WikiText-2), frente a la línea base del profesor Qwen/Qwen2.5-0.5B de 15,38. La librería declarada es `neuralops`, no `transformers`, y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con topología híbrida 3:1: 18/24 capas con operador disperso `bam_umoe` (`BAMUMoEBlock`) y 6/24 capas con GQA nativa |
| Parametros totales | 494.085.760 (494 M, según metadatos del Hub) |
| Parametros activos | No disponible (el operador es de mezcla de expertos, pero no se publica el número de expertos ni la activación efectiva) |
| Longitud de contexto | No disponible en la ficha; la evaluación se realizó con longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16) |
| Idiomas soportados | Inglés (según la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16, 942,46 MB) más adaptador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía de atención" determinista `hybrid_3_1`: las capas con índices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 se reemplazan por `bam_umoe` envuelto en `QwenAttentionAdapter`, mientras que las capas 3, 7, 11, 15, 19 y 23 conservan la atención softmax GQA preentrenada para mantener el enrutamiento contextual global y los anclajes de recuperación. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única proyección de salida y expansión de cabezas KV de 2 a 14. El operador admite enmascarado causal, manejo de GQA y RoPE gestionado por adaptador, con despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistió en una destilación en dos etapas con la arquitectura de caché offline de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor. La etapa 1 (30 % del presupuesto, 121 pasos) congeló embeddings, MLP y `lm_head`, entrenando solo `self_attn` y las normalizaciones de capa con AdamW (lr 2.0e-4, weight decay 0.01), pesos maestros en FP32 y AMP FP16 con `GradScaler`. Los detalles completos de la etapa 2 no aparecen en la información proporcionada.

## Capacidades

- Generación de texto causal en inglés, heredada de la base Qwen2.5-0.5B.
- Soporte de enmascarado causal autorregresivo y de GQA en las capas trasplantadas.
- Atención dispersa/subcuadrática mediante el operador `bam_umoe` en el 75 % de las capas.
- Destilación de representaciones ocultas como técnica de recuperación tras el trasplante.
- Capacidad de fine-tuning adicional limitada: el checkpoint está diseñado como artefacto de evaluación de arquitecturas, no como base generalista.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación comparativa de arquitecturas de atención: el checkpoint permite medir el impacto de sustituir capas GQA por operadores dispersos en un modelo de 0,5B, comparando su perplexity de 80,85 con la línea base de 15,38 y con otras variantes del mismo zoo.
- Validación de pipelines de destilación de conocimiento: sirve para reproducir y auditar el protocolo de dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, validación, secuencia 512, batch 8, grad_accum 4).
- Estudio del colapso post-trasplante: el salto de perplexity de 15,38 a 338.496,47 antes de la destilación es un dato de referencia para diseñar inicializaciones más estables en futuras sustituciones de capas.
- Pruebas de librería NeuralOps: permite ejercitar el registro `ATTENTION_REGISTRY`, el adaptador `QwenAttentionAdapter` y el despacho de kernel CUDA/Triton/PyTorch en un entorno controlado de 24 GB de VRAM.
- Generación de texto experimental en inglés: puede usarse para inspeccionar la calidad cualitativa de las salidas tras la cirugía, siempre con expectativas ajustadas a la perplexity obtenida.
- Benchmark de operadores dispersos: sirve como referencia para comparar `bam_umoe` frente a otras operatorias del zoo en el mismo esqueleto Qwen2.5-0.5B.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados) y en la model card:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexity del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Línea base GQA softmax causal |
| Perplexity del estudiante cero-shot tras trasplante | 338.496,47 | Justo después de sustituir 18/24 capas |
| Perplexity del estudiante tras destilación | 80,85 | WikiText-2 validación, tras destilación en dos etapas |
| Delta absoluto de perplexity | -338.415,61 | Cambio logrado mediante destilación |
| Reducción relativa de perplexity | 99,98 % | Recuperación desde el pico cero-shot |

Configuración de evaluación: WikiText-2 (`wikitext-2-raw-v1`, split de validación), longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, sobre NVIDIA GeForce RTX 3090 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (942,46 MB) más el estado de la caché KV y el runtime de NeuralOps; el entrenamiento de destilación se realizó en una RTX 3090 de 24 GB con 0 MB de VRAM del profesor.
- GPU recomendadas: una RTX 3090 de 24 GB fue suficiente para el protocolo completo de destilación; para inferencia basta con GPUs de consumo con 4 GB o más.
- GPU de consumo: cabe razonablemente en cualquier GPU con 4-8 GB de VRAM, como RTX 3060, RTX 4070 o superiores.
- Opciones de despliegue: la librería declarada es `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se publican artefactos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (`bam_umoe` híbrido 3:1) | 494 M | No disponible (evaluado a 512) | 80,85 (post-destilación) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | No disponible | 15,38 | Apache-2.0 (según el repositorio base) | Hugging Face, `transformers` |
| Otras variantes del Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT para el zoo | Leaderboard de Hoosai |

La comparativa directa más relevante es con el profesor Qwen2.5-0.5B, que obtiene 15,38 de perplexity frente a 80,85 de esta variante, es decir, una degradación de aproximadamente 65,5 puntos de perplexity pese a la recuperación del 99,98 % desde el colapso inicial.

## Limitaciones y advertencias

- La perplexity final (80,85) sigue muy por encima de la línea base (15,38): el modelo no está al nivel de su profesor para generación en producción.
- El trasplante provocó un colapso severo inicial (perplexity 338.496,47), lo que indica que el proceso es sensible y no reproduce condiciones de entrenamiento desde cero.
- Arquitectura dependiente de `neuralops` y de adaptadores personalizados; no se garantiza compatibilidad con `transformers` estándar ni con formatos de cuantización habituales.
- Idiomas: solo se declara inglés; el rendimiento multilingüe no está documentado.
- Contexto: no se documenta la longitud máxima soportada; la evaluación se hizo a 512 tokens y el RoPE usa theta 1.000.000.
- Riesgo de alucinación elevado al tratarse de un modelo pequeño (0,5B) tras cirugía y destilación sobre un dataset de evaluación (WikiText-2), lo que puede inducir sobreajuste al dominio.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Licencia MIT para el checkpoint, pero conviene revisar la licencia del modelo base Qwen2.5-0.5B antes de uso comercial derivado.

## Enlaces

- [Hugging Face: tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2](https://huggingface.co/tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2)
- [Modelo base Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- [Repositorio NeuralOps](https://github.com/tahamajs/NeuralOps)
- [Implementación `bam_umoe`](https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py)
- [Licencia MIT del proyecto](https://github.com/tahamajs/NeuralOps/blob/main/LICENSE)
- [Leaderboard Attention Zoo](https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard)
- [Resultados brutos: Hooshaai/neuralops-results](https://huggingface.co/datasets/Hooshaai/neuralops-results)
- [Dataset WikiText-2 (Salesforce/wikitext)](https://huggingface.co/datasets/Salesforce/wikitext)
