# tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` es un checkpoint experimental de `Qwen/Qwen2.5-0.5B` publicado por el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo. El modelo aplica una "cirugía de atención": sustituye 18 de las 24 capas de atención del transformer original por el operador `BlockTransformerHIBA`, una atención jerárquica por bloques con atención densa intra-bloque y atención dispersa top-k inter-bloque, combinadas en un único softmax. Las 6 capas restantes conservan la atención GQA nativa de Qwen2 como anclas de recuperación global.

Tras la sustitución, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 114.801,79 y alcanzando 399,26 en el split de validación. El modelo base de referencia (`Qwen/Qwen2.5-0.5B`) obtiene 15,38 de perplejidad en el mismo conjunto, por lo que el checkpoint dista mucho de igualar al profesor.

Es relevante como artefacto de investigación sobre atención subcuadrática y destilación de representaciones en modelos pequeños, no como modelo listo para producción. La licencia es MIT y el formato de pesos es safetensors en FP16 completo (aproximadamente 1.021 MB) más un adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atención híbrida: 18/24 capas `BlockTransformerHIBA` (atención jerárquica por bloques) y 6/24 capas GQA nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 completo más adaptador |
| Idiomas soportados | Inglés (`en` según la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, ~1.021,18 MB) más adaptador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión 896, 14 cabezas de query, 2 cabezas KV, dimensión de cabeza 64, RoPE con theta 1.000.000). La cirugía `hybrid_3_1` reemplaza las capas con índices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por `BlockTransformerHIBA` envuelto en `QwenAttentionAdapter`, y conserva las capas `[3, 7, 11, 15, 19, 23]` con GQA Softmax original. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida, para evitar el colapso de proyecciones no inicializadas.

El operador `BlockTransformerHIBA` realiza atención densa dentro de cada bloque y atención dispersa top-k entre bloques no locales, combinadas con un solo softmax sobre `[intra_scores | inter_scores]`. Soporta causalidad autoregresiva, GQA y RoPE, y despacha kernels en tres niveles (CUDA, Triton y PyTorch).

La destilación se hizo en dos etapas con caché offline de representaciones en una RTX 3090 de 24 GB. La etapa 1 (30 % del presupuesto, 124 pasos) congela embeddings, MLP y `lm_head`, y entrena solo atención y layer norms con AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping 1.0), minimizando MSE por capa más `0.25 · (1 - cos(h_s, h_t))`. La etapa 2 (70 % del presupuesto, 287 pasos) aplica destilación end-to-end de representaciones.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Atención híbrida con complejidad subcuadrática en el 75 % de las capas, orientada a eficiencia en secuencias largas.
- Soporte de GQA y RoPE mediante adaptador.
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint sirve para reproducir y analizar el impacto de sustituir atención GQA por `BlockTransformerHIBA` en un modelo de 0,5B, comparando perplejidad antes y después de la destilación.
- Experimentos de destilación de representaciones: la telemetría publicada (PPL pre-KD de 114.801,79 frente a post-KD de 399,26) permite evaluar protocolos de alineación de subespacios y destilación end-to-end en hardware de consumo.
- Benchmarking de kernels: al despachar en CUDA, Triton y PyTorch, es útil para medir rendimiento y corrección de implementaciones de atención jerárquica por bloques.
- Docencia y divulgación: ilustra de forma concreta qué ocurre al transplantar operadores de atención en un transformer preentrenado y cómo la destilación recupera parte del rendimiento.
- Prototipado de pipelines de generación de texto en inglés con la librería `neuralops`, siempre que se acepte la calidad reducida frente al modelo base.
- Evaluación de robustez y alucinación en modelos pequeños destilados, usando WikiText-2 como referencia controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA Softmax exacta en WikiText-2 validación |
| Perplejidad del estudiante cero-shot tras la cirugía | 114.801,79 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 399,26 | Métrica declarada en el `model-index` (WikiText-2 validación, seq len 512) |
| Delta absoluto de perplejidad | -114.402,54 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,65 % | Recuperación desde el pico cero-shot |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para secuencias moderadas.
- El autor realizó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor gracias a la caché offline de representaciones.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más; también en GPUs integradas o CPU con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la librería `neuralops` es la vía documentada; no se confirma compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, ya que el operador `BlockTransformerHIBA` no forma parte de esas pilas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` | 535M | No disponible | 399,26 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | Hasta 32.768 tokens | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente soportado |
| `Qwen/Qwen2.5-1.5B` | ~1.540M | Hasta 32.768 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa con el profesor muestra una brecha de perplejidad de más de 25 veces, lo que sitúa al checkpoint en una categoría experimental más que competitiva.

## Limitaciones y advertencias

- Calidad muy inferior al modelo base: la perplejidad post-destilación (399,26) es aproximadamente 26 veces la del profesor (15,38), lo que anticipa generaciones incoherentes o repetitivas.
- El pico cero-shot de 114.801,79 indica que el transplante de atención degrada gravemente el modelo antes de destilar.
- Entrenado y evaluado únicamente sobre WikiText-2 en inglés; no hay evidencia de generalización a otros dominios ni idiomas.
- Riesgo elevado de alucinación y de deriva en conversaciones multi-turno, dado el bajo rendimiento medido.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el repositorio original); conviene verificar la compatibilidad antes de redistribuir.
- Dependencia de la librería `neuralops` y de su registro de operadores (`ATTENTION_REGISTRY`); no es un checkpoint estándar de `transformers` y puede requerir código personalizado para cargarse.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- No se documentan longitudes de contexto efectivas tras la cirugía; el comportamiento en secuencias largas no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `BlockTransformerHIBA`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
