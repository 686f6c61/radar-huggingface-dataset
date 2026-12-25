# YichengXia/loom-yam-v4-tpu-v6e

## Resumen
Loom-YAM v4 (`60M-E51M-A86M-N20B`, `K = 3`, `V_out = 8.192`) es un modelo de lenguaje pequeño de arquitectura experimental híbrida desarrollado por YichengXia. El repositorio `loom-yam-v4-tpu-v6e` no contiene pesos listos para inferencia en PyTorch, sino checkpoints de entrenamiento en formato Orbax/OCDBT junto con registros de métricas (`metrics.jsonl`) de las ejecuciones de preentrenamiento en TPU v6e-1 y TPU v5e-8, más un experimento de ablación del punto de escritura del KV.

El modelo combina componentes poco convencionales: LoomFormer (atención tipo Loom con memoria dual vector/matriz), Mamba-3 (SSD exponencial-trapezoidal con estado RoPE complejo), YOCO (decoder-decoder que cachea una sola vez), Cross-Layer Attention, Value Embeddings, YaRN, Exclusive Self Attention, Engram (memoria condicional por n-gramas) y un módulo opcional de razonamiento tipo think. Los datos de entrenamiento provienen de finepdfs_edu_100BT-shuffled, climbmix-400b-shuffle, stackv2_edu_filtered, finemath y project_gutenberg_filtered, exclusivamente en inglés.

Es relevante ahora como artefacto de investigación reproducible sobre eficiencia de KV-cache y modelos recurrentes híbridos: el repositorio principal exportado para inferencia es `YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B`, y este repo sirve para reproducir y auditar el entrenamiento (4.600 pasos = 1,206B tokens en el run post-loop).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida LoomFormer + Mamba-3 + YOCO + CLA + Engram (según referencias de la model card) |
| Parametros totales | 60M (según nomenclatura `60M-E51M-A86M-N20B`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se referencia YaRN para extensión, sin longitud concreta) |
| Tipos de cuantizacion | No disponible en este repo (checkpoints Orbax en precisión de entrenamiento) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax OCDBT (JAX/Flax); la release de inferencia usa `model.safetensors` en otro repo |

## Arquitectura y entrenamiento
La model card describe un diseño no estándar: base tipo decoder-attention combinada con bloques Mamba-3 (SSD exponencial-trapezoidal con RoPE complejo y MIMO), la propuesta YOCO donde la KV se calcula y se cachea una única vez (coda), y Cross-Layer Attention para compartir grupos de KV entre capas. Se añaden Value Embeddings (tipo ResFormer/modded-nanogpt), YaRN para extensión de contexto, Exclusive Self Attention (base de una variante XSA+ con ReLU unilateral) y Engram, una memoria condicional mediante tablas de n-gramas escalables. La nomenclatura `60M-E51M-A86M-N20B` sugiere 60M parámetros base, embeddings/donor de 51M y una tabla Engram de 86M con 20B de tokens vistos, aunque no se detalla la descomposición exacta.

El entrenamiento se ejecutó en TPU v6e-1 y TPU v5e-8 usando JAX/Flax y Orbax. El run principal (`v4_ablation_8k_k3_post_loop`) completó 4.600 pasos equivalentes a 1,206B tokens, con `K = 3` y vocabulario de salida `V_out = 8.192`, y se compara contra un control pre-attention de parámetros y FLOPs equivalentes. No se documentan fases de RLHF o DPO; los datos de entrada son cinco corpus en inglés (PDFs educativos, Stack v2 filtrado, FineMath, Project Gutenberg y ClimbMix).

## Capacidades
- Generación de texto en inglés (modelo base, sin ajuste de instrucciones documentado).
- Componente Engram para memorización condicional por n-gramas.
- Componente opcional de razonamiento tipo think (etiquetas think) según referencias de la model card.
- Diseño orientado a reducir memoria de KV-cache (YOCO + CLA + Mamba-3), útil en despliegues de streaming/contexto largo.
- No se documenta tool calling, function calling, agentes, visión ni audio.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso
- Investigación reproducible de eficiencia de KV-cache: usar estos checkpoints para replicar el experimento de ablación entre `post_loop` y `pre_attn` y medir impacto en memoria y perplejidad.
- Comparativa de arquitecturas híbridas (Mamba-3 + atención + YOCO): evaluar en TPU v6e/v5e la interacción entre capas recurrentes y capas de atención cacheada.
- Estudio de Engram como módulo de memoria condicional: analizar cómo la tabla de n-gramas donante afecta a tareas de recuperación de conocimiento.
- Benchmarking pequeño de inferencia en inglés: modelos de 60M sirven para tests unitarios de kernels JAX/Flax y para medir throughput por paso en hardware de bajo perfil.
- Prototipado académico de decodificación con ventana extensible vía YaRN: validar el comportamiento del modelo al ampliar contexto con mscale configurado, sin coste de GPU grande.
- Formación y docencia: usar el repo para mostrar el pipeline completo JAX/Flax/Orbax en TPU (entrenamiento + logging a `metrics.jsonl`) como ejemplo didáctico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (versión exportada safetensors): no disponible en este repositorio; con 60M parámetros en FP16 se situaría en el orden de ~120 MB de pesos, aunque la tabla Engram y los buffers de estado Mamba-3 añaden overhead no documentado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en TPU v6e-1 y TPU v5e-8; la release de inferencia se anuncia para CPU/CUDA/MPS.
- Cabe en GPU consumer: sí, previsiblemente (arquitectura de 60M parámetros), aunque no se publican cifras exactas.
- Opciones de despliegue: JAX/Flax nativo (reconstrucción del modelo desde el código del repo `Yet_Another_Model`); para servido cómodo se indica la versión PyTorch en `Loom-YAM-v4-60M-E51M-A86M-N20B`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-YAM v4 (este) | 60M | No disponible | Sin benchmarks publicados | Apache 2.0 | Checkpoints Orbax + release PyTorch |
| Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B (mismo autor) | 76M | No disponible | Sin benchmarks publicados | No disponible en esta info | Hugging Face (mismo autor) |
| Quark-150M-128K-Base (referencia citada) | 150M | 128K | No disponible | No disponible | Hugging Face |
| Pythia-70M (referencia de categoría) | 70M | 2K | Múltiples benchmarks públicos | Apache 2.0 | Hugging Face |

Nota: la comparativa se limita a coincidencia de escala; no hay números de benchmarks de este modelo para contrastar.

## Limitaciones y advertencias
- Es un repo de checkpoints de entrenamiento (Orbax/OCDBT) para JAX/Flax, no una release lista para inferencia; el flujo real de uso requiere reconstruir el modelo con el código del repositorio `Yet_Another_Model`.
- Solo entrena sobre datos en inglés; no hay evidencia de capacidades multilingües.
- Es un modelo base a 4.600 pasos (1,206B tokens): no consta ajuste por instrucciones ni alineamiento (IG/RLHF/DPO), por lo que la utilidad conversacional es limitada.
- Riesgo de alucinación alto por tamaño y falta de alineamiento; el módulo Engram puede reforzar recuperación pero también introducir copia errónea de n-gramas.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de datos (FineWeb EDU, Stack v2, etc.) y los modelos donantes (Qwen4) pueden añadir obligaciones adicionales no detalladas aquí.
- El componente de razonamiento tipo think no está documentado con métricas; su activación puede degradar el rendimiento en tareas no razonadoras.
- Al tratarse de un artefacto experimental de un solo autor, no hay garantías de mantenimiento ni estabilidad de la API.

## Enlaces
- Modelo (este repo): https://huggingface.co/YichengXia/loom-yam-v4-tpu-v6e
- Release de inferencia PyTorch: https://huggingface.co/YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B
- Código de entrenamiento (JAX/Flax): https://github.com/xiayicheng3-code/Yet_Another_Model
- Código PyTorch/Triton (K=2 A/B): https://github.com/xiayicheng3-code/Chunkwise_Recurrent_Transformer
- Serie Splice (Pythia 2.8B): https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice
- Datasets: https://huggingface.co/datasets/YichengXia/qwen4-donor-8k y https://huggingface.co/datasets/YichengXia/loom-yam-v4-data
- Paper LoomFormer: https://arxiv.org/abs/2611.30634
- Paper Mamba-3: https://arxiv.org/abs/2603.15569
- Paper YOCO: https://arxiv.org/abs/2405.05254
- Paper Cross-Layer Attention: https://arxiv.org/abs/2405.12981
- Paper Value Residual: https://arxiv.org/abs/2410.17897
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Paper Exclusive Self Attention: https://arxiv.org/abs/2603.09078
- Paper Engram: https://arxiv.org/abs/2601.07372
- Paper Over-Tokenized Transformer: https://arxiv.org/abs/2501.16975
- Paper Attention Sinks: https://arxiv.org/abs/2309.17453
- Referencia modded-nanogpt: https://github.com/KellerJordan/modded-nanogpt
- Modelo Qwen4-35B-A3B (donante): https://huggingface.co/Qwen/Qwen4-35B-A3B
