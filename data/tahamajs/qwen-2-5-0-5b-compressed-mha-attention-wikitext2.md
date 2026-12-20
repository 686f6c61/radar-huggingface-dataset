# tahamajs/qwen-2.5-0.5b-compressed-mha-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-compressed-mha-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` (501,8 M de parametros) en el que el autor, tahamajs, ha sustituido quirurgicamente 18 de las 24 capas de atencion del decoder por el operador `compressed_mha_attention` (`CompressedDistilBertAttention`, basado en SVD truncada conjunta) de la libreria NeuralOps. El resultado es un modelo hibrido con topologia 3:1: 18 capas usan atencion comprimida y 6 capas conservan la atencion GQA original de Qwen2 como anclas de recuperacion contextual.

Tras el transplante, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre representaciones ocultas usando WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), lo que redujo la perplejidad en validacion de 366.648,51 (estado cero-shot tras la cirugia) a 78,13. El profesor original, `Qwen/Qwen2.5-0.5B`, obtiene 15,38 en la misma metrica, por lo que la brecha de calidad sigue siendo considerable.

Es relevante ahora como ejemplo reproducible de "attention surgery": un experimento abierto (licencia MIT, pesos en safetensors, libreria `neuralops`) que documenta el coste real de sustituir atencion softmax por operadores subcuadraticos en un modelo causal pequeno, incluyendo telemetria de destilacion y detalles de implementacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 18/24 capas con `compressed_mha_attention` (SVD truncada) y 6/24 con GQA softmax nativa de Qwen2 |
| Parametros totales | 501.827.200 (segun metadatos del Hub); la model card cita 494 M para el modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explicitamente; la evaluacion se hizo con secuencia de 512 tokens. El modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 957,21 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en` en la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |
| Libreria | `neuralops` |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Dimension del modelo | D=896, 24 capas, H_q=14, H_kv=2, d_h=64 |
| RoPE | Si, theta = 1.000.000 |
| Kernel dispatch | CUDA / Triton / PyTorch (3 niveles) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 de 24, el 75%) se reemplazan por `compressed_mha_attention` envuelto en un `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] (6 de 24, el 25%) mantienen la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `CompressedDistilBertAttention` soporta enmascaramiento causal, GQA y RoPE.

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2. La etapa 1 (30% del presupuesto, 107 pasos) congela embeddings, MLP y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr=2,0e-4, weight_decay=0,01, grad clipping 1,0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando una combinacion de MSE por capa y perdida coseno (MSE + 0,25 * (1 - cos(h_s, h_t))). La destilacion se ejecuto con la arquitectura de cacheado offline de representaciones de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM de profesor en GPU. La descripcion de la segunda etapa no aparece completa en la informacion disponible.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la cirugia y la destilacion limitada a WikiText-2.
- Soporte de tool calling / function calling: no disponible de forma verificada en este checkpoint; el modelo base Qwen2.5 si lo soporta, pero no hay evidencia de que la cirugia lo preserve.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: la model card declara solo ingles; el modelo base es multilingue, pero el ajuste se hizo solo con WikiText-2 en ingles.
- Modo thinking, vision o audio: no disponible.
- Atencion causal con GQA y RoPE en las capas ancla; atencion comprimida subcuadratica en las capas transplantadas.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion softmax por operadores SVD en modelos causales pequenos, comparando directamente contra el profesor Qwen2.5-0.5B con la misma metrica de perplejidad.
- Experimentos de destilacion de representaciones: la telemetria publicada (perplejidad pre-KD de 366.648,51 y post-KD de 78,13) permite validar pipelines de destilacion en dos etapas con cacheado offline de representaciones en una sola GPU de 24 GB.
- Prototipado de modelos ligeros en ingles: con 501,8 M de parametros y pesos FP16 de 957,21 MB, cabe en GPUs de consumo y sirve para pruebas de generacion de texto en entornos de desarrollo sin infraestructura dedicada.
- Evaluacion de operadores de la libreria NeuralOps: permite probar el kernel dispatch CUDA/Triton/PyTorch y el `QwenAttentionAdapter` en un modelo real antes de escalar a tamanos mayores.
- Docencia y divulgacion tecnica: ejemplo concreto de "attention surgery" con topologia hibrida 3:1, util para explicar compromisos entre eficiencia de atencion y calidad de recuperacion contextual.
- Baseline negativo en benchmarks de perplejidad: util como cota inferior documentada (PPL 78,13 frente a 15,38 del profesor) al comparar metodos de compresion de atencion en WikiText-2.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot pre-KD | 366.648,51 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante post-KD | 78,13 | Tras destilacion de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -366.570,37 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,98% | Recuperacion desde el pico post-cirugia |

Evaluacion sobre WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, batch_size=8, grad_accum=4, en NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (957,21 MB) mas overhead de activaciones y cache KV; el modelo base de 0,5B suele ejecutarse con comodidad en 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor uso una RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en GPUs integradas con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la model card indica la libreria `neuralops` con kernel dispatch CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint con operador de atencion no estandar, la carga en esos motores requeriria soporte especifico del operador `compressed_mha_attention`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-compressed-mha-attention-wikitext2` | 501,8 M | No disponible (evaluado a 512) | 78,13 | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | Hasta 32.768 tokens | 15,38 | Apache 2.0 (modelo base) | Hugging Face, ampliamente soportado |
| `distilbert-base-uncased` | 66 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables con atencion subcuadratica en el mismo rango de tamano dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad post-destilacion (78,13) sigue siendo aproximadamente 5 veces peor que la del profesor (15,38), por lo que la calidad de generacion es sustancialmente inferior.
- La destilacion se hizo exclusivamente sobre WikiText-2 en ingles; el modelo puede degradarse fuera de ese dominio y no hay evaluacion multilingue.
- El checkpoint usa un operador de atencion no estandar (`compressed_mha_attention`) que requiere la libreria `neuralops` o un adaptador compatible; no es cargable directamente en motores de inferencia convencionales sin soporte del operador.
- Riesgo de alucinacion elevado por la degradacion de calidad y la falta de evaluacion en tareas de razonamiento, codigo o dialogo.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base y los de WikiText-2.
- Restricciones de licencia: MIT para este checkpoint; el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse para uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- No se publican pesos cuantizados ni datos de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-compressed-mha-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_mha_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
