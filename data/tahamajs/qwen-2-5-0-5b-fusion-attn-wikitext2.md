# tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2

## Resumen

`qwen-2.5-0.5b-fusion-attn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` publicado por el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo. El modelo sustituye 18 de las 24 capas de atencion del decodificador Qwen2 por el operador `fusion_attn` (`FUSIONATTN`), una atencion hibrida con gating por bloques que ejecuta atencion densa en secuencias cortas (N <= 128) y atencion dispersa por bloques en secuencias largas. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA softmax nativa de Qwen2 como anclas de recuperacion contextual.

Tras la cirugia de atencion, el autor aplica una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) para recuperar la calidad del modelo base. El resultado es un modelo de 535.963.552 parametros (494M segun la model card) con arquitectura hibrida 3:1, pensado como pieza de un benchmark controlado de arquitecturas de atencion, no como un modelo listo para produccion.

Su relevancia es metodologica: demuestra que es posible sustituir el 75% de las capas de atencion de un transformer de 0.5B y recuperar parcialmente el rendimiento mediante destilacion de representaciones ocultas, aunque la perplejidad final (6.215,12) sigue siendo muy superior a la del profesor (15,38).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Qwen2 con 18/24 capas de atencion reemplazadas por `fusion_attn`: atencion dispersa con gating por bloques; 6/24 capas GQA softmax nativas) |
| Parametros totales | 535.963.552 (metadatos del Hub); 494M segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1.022,33 MB, mas adaptador) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; el campo de idiomas del Hub no esta disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000, GQA). Sobre esa base se aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `fusion_attn` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion GQA original. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `fusion_attn` despacha kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en destilacion de representaciones ocultas en dos etapas ejecutada en una NVIDIA GeForce RTX 3090 (24 GB) con la arquitectura de cache offline de representaciones de NeuralOps. La etapa 1 (30% del presupuesto, 136 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norm con AdamW (lr=2.0e-4, weight decay 0.01, gradient clipping 1.0), pesos maestros FP32 y AMP FP16 con GradScaler, minimizando MSE por capa sobre estados ocultos. La etapa 2 no queda descrita con detalle en la informacion disponible. No se menciona RLHF ni DPO. La evaluacion se realiza en WikiText-2 validacion con longitud de secuencia 512, batch_size 8 y grad_accum 4.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Soporte de atencion causal y GQA (conversion de 2 a 14 cabezas KV en las capas transplantadas).
- Atencion hibrida: densa para secuencias cortas (N <= 128) y dispersa con gating por bloques para secuencias largas.
- Capacidad de recuperacion contextual global gracias a las 6 capas GQA softmax ancla.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Soporte multilingue no documentado (etiqueta `en` en la model card).

## Casos de uso

- Investigacion sobre arquitecturas de atencion subcuadratica: el checkpoint sirve como punto de comparacion controlado frente a variantes del Attention Surgery Zoo para medir el impacto de ratios hibridos (3:1) en modelos compactos de 0.5B.
- Estudio de destilacion de conocimiento post-cirugia: permite reproducir el protocolo de destilacion de representaciones ocultas en dos etapas y analizar la recuperacion de perplejidad (de 176.122,80 a 6.215,12) con presupuesto reducido en una RTX 3090.
- Analisis de transferencia de pesos bajo cirugia de atencion: evaluar el efecto de heredar `q_proj`/`k_proj`/`v_proj`/`o_proj` del profesor y expandir cabezas KV de 2 a 14.
- Experimentos de eficiencia a secuencias largas: el operador `fusion_attn` permite medir el coste y la calidad de la ruta dispersa por bloques frente a la atencion densa en secuencias mayores de 128 tokens.
- Docencia e investigacion academica sobre attention surgery y modelos hibridos: el checkpoint y sus metricas crudas en `Hooshaai/neuralops-results` sirven para ilustrar el compromiso entre complejidad subcuadratica y capacidad de recuperacion global.
- Base para futuros fine-tuning experimentales en ingles: al ser un modelo causal con licencia MIT y pesos FP16, puede usarse como semilla en estudios que no requieran calidad de produccion.
- No se recomienda para aplicaciones de produccion orientadas a usuario final dado el deterioro de perplejidad frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, secuencia 512, RTX 3090 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad zero-shot del estudiante (post-cirugia, pre-destilacion) | 176.122,80 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante (post-destilacion) | 6.215,12 | Metrica oficial `perplexity` del model-index (no verificada) |
| Delta absoluto de perplejidad | -169.907,68 | Cambio logrado por destilacion |
| Reduccion relativa de perplejidad | 96,47% | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1-1,2 GB de pesos (1022,33 MB en FP16 completo) mas el adaptador y el overhead de activaciones y caché KV; margen recomendado de 2-3 GB totales.
- Con cuantizacion de 8 bits cabria en ~0,6-0,7 GB y en 4 bits en ~0,35-0,4 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer con >= 4 GB de VRAM (p. ej. RTX 3060, RTX 4060, RTX 4090); en datacenter, A100, H100 o incluso T4 sirven sin problema. El autor entreno en una RTX 3090 24 GB.
- Opciones de despliegue: la libreria nativa del checkpoint es `neuralops`, por lo que la carga requiere ese ecosistema (adaptador Qwen2 + `fusion_attn`). No hay conversion documentada a GGUF, llama.cpp, Ollama, vLLM o TGI; al ser un safetensors con operador personalizado, la portabilidad fuera de neuralops no esta garantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atendion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-fusion-attn-wikitext2` | 535.963.552 (494M model card) | No disponible (evaluado a 512) | Hibrida 3:1 (`fusion_attn` + GQA) | MIT | Hub, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 (segun documentacion de Qwen2.5) | GQA softmax densa | Apache 2.0 (modelo base) | Hub, amplio soporte (transformers, vLLM, GGUF) |
| Otras variantes del Attention Surgery Zoo | No disponibles en esta ficha | No disponible | Diversas (attention-zoo) | MIT | Leaderboard de Hugging Face Spaces |

Frente al modelo base, la variante es experimental y presenta una perplejidad en WikiText-2 ~400 veces mayor (6.215,12 frente a 15,38), aunque la comparativa debe leerse como demostracion de viabilidad de la cirugia de atencion, no como mejora de calidad. La licencia MIT del derivado permite uso comercial si se respeta la del modelo base.

## Limitaciones y advertencias

- Perplejidad en WikiText-2 de 6.215,12 frente a 15,38 del profesor: el deterioro de calidad es drastico y no apto para generacion de texto en produccion.
- Puede presentar alucinaciones y degeneracion de texto con mayor probabilidad que el modelo base; no hay evaluaciones de seguridad, sesgos ni alineamiento.
- Solo se etiqueta ingles en la model card; el campo de idiomas del Hub no esta disponible.
- La metrica de perplejidad del model-index figura como `verified: false` (declarada por el autor).
- Contexto no especificado de forma explicita; no debe asumirse que herede los 32.768 tokens de Qwen2.5-0.5B sin verificar el adaptador.
- Dependencia del ecosistema `neuralops` y del operador `fusion_attn`: sin kernel CUDA/Triton acorde, el modelo puede no ejecutarse correctamente; no hay conversiones publicadas a GGUF, vLLM u otros runners.
- Las 6 capas GQA ancla y las 18 `fusion_attn` tienen comportamientos distintos segun longitud de secuencia (umbral N <= 128), lo que puede causar cambios de comportamiento no deterministicos frente al modelo base.
- Licencia MIT del derivado, pero conviene revisar las condiciones del modelo base `Qwen/Qwen2.5-0.5B` si se reutilizan pesos o se redistribuye.
- No se documenta cuantizacion, soporte de tool calling, agentes ni vision: no asumir esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
