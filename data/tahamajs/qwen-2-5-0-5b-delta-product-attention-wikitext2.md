# tahamajs/qwen-2.5-0.5b-delta-product-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-delta-product-attention-wikitext2` es un checkpoint experimental de `Qwen/Qwen2.5-0.5B` publicado por el usuario tahamajs dentro del proyecto NeuralOps ("Attention Surgery Zoo"). El modelo sustituye 18 de las 24 capas de atencion del transformer original por el operador `delta_product_attention` (DeltaProductAttention, de la familia de "gated" / PaTH attention con productos de Householder), manteniendo 6 capas con la atencion GQA softmax nativa de Qwen2 como anclas de recuperacion. El objetivo declarado es explorar atencion subcuadratica/lineal en modelos causales pequenos (0,5B) mediante cirugia de atencion y destilacion de conocimiento posterior.

El checkpoint se ha destilado en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) con un presupuesto de 7 pasos de optimizacion y 201 segundos de reloj en una RTX 3090. Los resultados reportados por el autor son preocupantes: la perplejidad del estudiante es `inf` tanto antes como despues de la destilacion, frente a 15,38 del modelo profesor `Qwen/Qwen2.5-0.5B`. Es, por tanto, un artefacto de investigacion reproducible, no un modelo listo para produccion.

La relevancia radica en el enfoque metodologico (adaptador de atencion, herencia de pesos `q_proj`/`k_proj`/`v_proj`/`o_proj`, expansion GQA de 2 a 14 cabezas KV) y en el codigo asociado en la libreria NeuralOps, mas que en la calidad del checkpoint resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas `delta_product_attention` + 6/24 capas GQA softmax nativas |
| Parametros totales | 533.525.884 (metadatos del Hub); la model card cita 494M para el base |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-0.5B; no se documenta en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en FP16, 1017,66 MB, mas adaptador) |
| Idiomas soportados | ingles (`language: en` en la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (full FP16 + adaptador) |
| Dimensiones del base | 24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE theta=1.000.000 |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" determinista con ratio `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` (18 de 24, 75%) se sustituyen por `DeltaProductAttention` envuelto en un `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` (6 de 24, 25%) conservan la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 para acomodar GQA, y una unica `o_proj` sin duplicar. El operador DeltaProductAttention se describe como un mecanismo de estado con reflexiones ortogonales de Householder acumuladas por secuencia, con isometria estricta, espectro acotado y preservacion de norma; el autor lo asocia a "Householder Product & PaTH Attention". El despacho de kernels es de tres niveles: CUDA / Triton / PyTorch.

El entrenamiento consiste en destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, `seq_len=512`, `batch_size=8`, `grad_accum=4`). La etapa 1 (30% del presupuesto, 2 pasos) congela embeddings, MLPs y `lm_head` y entrena solo `self_attn` y layer norms con AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping 1.0), FP32 con AMP FP16, minimizando MSE por capa mas 0,25 veces (1 - coseno) entre estados ocultos estudiante y profesor. La etapa 2 (70% del presupuesto, 5 pasos) relaja el peso del termino coseno a 0,50 y baja el learning rate a `6.0e-5`, con `lm_head` omitido para maximizar throughput. La destilacion se ejecuto con la arquitectura de cache offline de representaciones de NeuralOps en una RTX 3090 de 24 GB, con 0 MB de VRAM de profesor, 7 pasos totales y 201,0 s de reloj, con un pico de 20.973 MB de VRAM asignada.

## Capacidades

- Generacion de texto causal autorregresiva (pipeline `text-generation`).
- Conversacion multi-turno declarada en los tags (`conversational`), aunque la calidad efectiva no es verificable dado el resultado de perplejidad infinita.
- Atencion con complejidad subcuadratica en 18 de 24 capas, lo que en teoria reduce el coste de secuencias largas.
- Capacidades de tool calling, function calling y uso de agentes: no disponibles / no documentadas.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como punto de partida reproducible para estudiar el impacto de sustituir atencion softmax por operadores de estado tipo Householder en modelos de 0,5B, comparando curvas de perplejidad y estabilidad numerica.
- Banco de pruebas de "attention surgery": permite validar el adaptador `QwenAttentionAdapter`, la herencia de pesos `q/k/v/o_proj` y la expansion GQA 2 a 14 en un modelo pequeno antes de escalar a tamanos mayores.
- Desarrollo de kernels CUDA/Triton: al usar despacho de tres niveles, es un caso de prueba util para medir correccion y rendimiento de implementaciones de `DeltaProductAttention` frente a la referencia en PyTorch.
- Experimentos de destilacion de representaciones: el protocolo de dos etapas con congelacion selectiva y cache offline de estados ocultos se puede reutilizar como plantilla para otros modelos base y otros datasets.
- Docencia y divulgacion tecnica: ejemplo concreto de por que una cirugia de atencion sin destilacion suficiente produce colapso (perplejidad `inf`) y de como diagnosticarlo.
- Analisis de fallos de entrenamiento: el caso documenta un fallo claro (7 pasos totales, perplejidad infinita) que puede usarse para estudiar presupuestos minimos de destilacion y criterios de parada.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | GQA softmax causal de referencia en WikiText-2 val, `seq_len=512` |
| Perplejidad del estudiante antes de destilacion | `inf` | Tras el transplante quirurgico de 18/24 capas |
| Perplejidad del estudiante tras destilacion | `inf` | Tras las dos etapas de destilacion |
| Delta absoluto de perplejidad | `nan` | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | N/A | Recuperacion porcentual desde el pico posterior a la cirugia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repo (1,2 GB) y los 533,5M parametros en FP16, el peso ronda 1,0-1,1 GB, por lo que cabe holgadamente en GPUs consumer de 8 GB o incluso menos con cuantizacion.
- GPU recomendadas para el entrenamiento documentado: NVIDIA GeForce RTX 3090 de 24 GB (pico de 20.973 MB asignados durante la destilacion).
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060/4060 (8-12 GB) y superiores, siempre que la implementacion de `DeltaProductAttention` y sus kernels CUDA/Triton funcionen en esa arquitectura.
- Opciones de despliegue: la model card solo referencia la libreria `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede asumir soporte directo.
- Latencia y throughput: no disponibles. El unico dato temporal es el tiempo de destilacion (201,0 s para 7 pasos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val, seq 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-delta-product-attention-wikitext2` | 533,5M (metadatos Hub) | no disponible | `inf` | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | no disponible en esta ficha | 15,38 | Apache 2.0 (segun el modelo base; no verificado en la informacion proporcionada) | Hugging Face, amplio soporte de ecosistema |
| Otros modelos de ~0,5B con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de atencion lineal o hibrida de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es funcional: la perplejidad reportada es `inf` antes y despues de la destilacion, lo que indica un colapso de la distribucion de salida. No debe usarse en produccion ni como base de fine-tuning sin una nueva destilacion y validacion.
- El presupuesto de destilacion es extremadamente bajo (7 pasos totales, 201 s), lo que explica el resultado; no hay evidencia de que el enfoque sea inviable, solo de que este checkpoint no esta entrenado.
- La model card solo declara ingles; no hay evaluacion multilingue.
- Riesgo de alucinacion: no evaluado, pero al tratarse de un modelo con perplejidad infinita la generacion sera inutil o degenerada.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base `Qwen/Qwen2.5-0.5B` tiene su propia licencia que debe respetarse en uso derivado; no se detalla en la informacion proporcionada.
- La implementacion depende de la libreria `neuralops` y de kernels CUDA/Triton propios; no hay pesos GGUF ni integracion documentada con servidores de inferencia estandar, lo que limita el despliegue.
- La cifra de parametros difiere entre los metadatos del Hub (533.525.884) y la model card (494M para el base); conviene verificar el conteo real antes de planificar recursos.
- El campo de idiomas del Hub figura como no disponible aunque la model card declara `en`.
- No hay informacion sobre sesgos, datos de preentrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-delta-product-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `DeltaProductAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
