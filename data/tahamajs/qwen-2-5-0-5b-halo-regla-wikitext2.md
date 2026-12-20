# tahamajs/qwen-2.5-0.5b-halo-regla-wikitext2

## Resumen

`qwen-2.5-0.5b-halo-regla-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido quirúrgicamente 18 de las 24 capas de atención del transformer original por el operador `halo_regla` (`HALOReGLAAttention`) de la librería NeuralOps. Se trata de un híbrido 3:1 que combina atención softmax densa con atención lineal rectificada mediante compuertas aprendidas por cabeza, con el objetivo de reducir la complejidad de la atención de cuadrática a lineal durante el prefill y constante durante la decodificación.

El modelo forma parte del proyecto "NeuralOps Attention Surgery Zoo", una iniciativa de investigación que estudia la viabilidad de transplantar operadores de atención subcuadráticos en modelos compactos sin perder calidad. El checkpoint se ha sometido a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`).

Es relevante ahora porque documenta de forma transparente un resultado negativo: tras el transplante y la destilación, la perplejidad en WikiText-2 se mantiene en 469.420,98 frente a los 15,38 del modelo profesor, lo que evidencia que la sustitución de atención en un modelo de 0,5B sin un presupuesto de entrenamiento suficiente degrada gravemente el rendimiento. Es un caso de estudio útil para investigadores que evalúan arquitecturas híbridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `HALOReGLAAttention` (softmax densa + atención lineal con rectificación ELU+1 y compuerta por cabeza) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 494M (heredados de Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero no se especifica para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos en FP16 completo, 1021,81 MB, más un adaptador) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | MIT |
| Formato de pesos | FP16 completo + adaptador (librería `neuralops`) |

## Arquitectura y entrenamiento

El operador `HALOReGLAAttention` (`halo_regla`) fusiona dos flujos paralelos mediante una compuerta aprendida por cabeza: una atención softmax densa con caché KV convencional y una atención lineal con rectificación ELU+1 que ofrece complejidad O(N) en prefill y O(1) en decodificación. La caché resultante es una tupla `(K_dense, V_dense, linear_state)` donde `linear_state` contiene `(S_mat, Z_vec)` para el estado recurrente de la atención lineal. El modelo base tiene 24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV y dimensión por cabeza d_h=64, con RoPE (theta=1.000.000) gestionado por el adaptador y soporte de GQA.

La cirugía `hybrid_3_1` sustituye las capas en los índices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` y conserva la GQA nativa en `[3, 7, 11, 15, 19, 23]` como anclas de recuperación contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicación. El entrenamiento se realizó mediante la arquitectura de caché offline de representaciones de NeuralOps (§21.1) en una RTX 3090 de 24 GB con 0 MB de VRAM del profesor, en dos etapas: la etapa 1 (30% del presupuesto, 105 pasos) congela el backbone y entrena solo `self_attn` y `layernorm` con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), AMP FP16 con `GradScaler` y una pérdida de MSE por capa más 0,25·(1 − coseno) entre estados ocultos; la etapa 2 (70% del presupuesto) realiza destilación de representaciones de extremo a extremo.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Razonamiento y generación de código heredados del modelo base Qwen2.5-0.5B, aunque gravemente degradados por la cirugía (perplejidad 469.420,98 en WikiText-2).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-0.5B lo soporta, pero el transplante puede haberlo degradado.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: atención híbrida subcuadrática con caché recurrente, pensada para eficiencia en contextos largos.

## Casos de uso

- Investigación en arquitecturas de atención eficiente: el checkpoint sirve como referencia experimental para medir el impacto real de sustituir atención softmax por atención lineal en modelos compactos, comparando la perplejidad de 469.420,98 frente a los 15,38 del profesor.
- Estudio de técnicas de destilación de conocimiento: la documentación detallada del protocolo en dos etapas (alineamiento de subespacio con backbone congelado y destilación de representaciones de extremo a extremo) permite reproducir y comparar variantes de KD.
- Análisis de la cirugía de atención (`attention surgery`): los índices exactos de las capas transplantadas y las anclas GQA permiten estudiar qué patrones de atención son críticos para la recuperación contextual en modelos pequeños.
- Benchmarking de operadores `halo_regla`: útil para validar la implementación CUDA/Triton/PyTorch del operador y su caché `(K_dense, V_dense, linear_state)` en tareas de generación causal.
- Educación y divulgación técnica: ejemplo didáctico de cómo un transplante arquitectónico sin presupuesto de entrenamiento suficiente provoca un colapso de perplejidad, con telemetría completa publicada.
- Prototipado de despliegue con la librería NeuralOps: permite probar el flujo de serialización determinista de pesos y el adaptador `QwenAttentionAdapter` en un entorno real.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Línea base GQA softmax causal |
| Perplejidad del estudiante antes de KD | 469.420,98 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante tras KD | 469.420,98 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | +0,00 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 0,00% | Recuperación desde el pico post-cirugía |

Medido en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4` en una NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en FP16 (tamaño de pesos 1021,81 MB) más la caché KV y el estado recurrente de la atención lineal; en cuantización de 8 bits o 4 bits se reduciría a la mitad o un cuarto, aunque no se han publicado checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó y evaluó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería `neuralops` es la vía documentada, con despacho de kernels CUDA, Triton y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos en GGUF impide su uso directo en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-halo-regla-wikitext2` | 494M | No disponible | 469.420,98 | MIT | Hugging Face (140 descargas) |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens | 15,38 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face |

El checkpoint experimental presenta una degradación de perplejidad de más de cuatro órdenes de magnitud respecto a su profesor, por lo que no es competitivo con el modelo base en tareas de generación. Su interés es exclusivamente de investigación en arquitecturas de atención eficiente.

## Limitaciones y advertencias

- La perplejidad de 469.420,98 evidencia un colapso funcional: el modelo no es apto para uso en producción ni para tareas de generación de texto de calidad.
- La destilación en dos etapas no logró reducir la perplejidad (delta +0,00), lo que sugiere que el protocolo o el presupuesto de entrenamiento son insuficientes para recuperar el rendimiento tras el transplante.
- Sesgos conocidos: no documentados, pero hereda los sesgos de Qwen2.5-0.5B y añade los propios de un entrenamiento de destilación sobre WikiText-2, un corpus enciclopédico en inglés.
- Riesgo de alucinación: muy elevado dado el nivel de perplejidad; la generación puede ser incoherente.
- Limitaciones de idioma: solo inglés según la model card.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen2.5-0.5B está bajo Apache 2.0, por lo que conviene revisar la compatibilidad en despliegues comerciales.
- Caveat de producción: la dependencia de la librería `neuralops` y la ausencia de formatos GGUF o cuantizaciones estándar limitan las opciones de despliegue; no se han publicado evaluaciones de seguridad, sesgo ni robustez.
- El checkpoint se creó en noviembre de 2026 y se actualizó en diciembre de 2026; la información sobre su mantenimiento futuro no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-halo-regla-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `halo_regla`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/halo_regla.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
