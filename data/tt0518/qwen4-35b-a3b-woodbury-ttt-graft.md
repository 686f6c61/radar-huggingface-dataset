# TT0518/Qwen4-35B-A3B-woodbury-ttt-graft

## Resumen
El modelo `TT0518/Qwen4-35B-A3B-woodbury-ttt-graft` es un adaptador de tipo graft (injerto) para Test-Time Training (TTT) construido sobre el backbone congelado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, una variante cuantizada en MLX del modelo Qwen4 de 35B parametros totales con arquitectura MoE (A3B indica aproximadamente 3B parametros activos). El adaptador, de tan solo 165 MB y 43,28M parametros en `f32`, implementa diez capas TTT-MLP Pre-LN injertadas periodicamente sobre las capas 3, 7, 11, ..., 39 del backbone, usando actualizaciones de pesos rapidos mediante la identidad de Woodbury / Sherman-Morrison en un kernel Metal personalizado para Apple Silicon.

El proposito del modelo es mejorar la perplejidad y la capacidad de recall en contexto largo sin modificar en absoluto los pesos del backbone (delta de pesos = 0.0). El adaptador aprende en tiempo de inferencia pesos rapidos de memoria asociativa de coste O(1) (7,50 MiB de estado `f32` independientemente de la longitud de contexto), lo que lo hace atractivo para escenarios de RAG bilingue (ingles y japones) con ventanas de hasta 32K tokens en hardware Apple.

Es relevante ahora porque demuestra que es viable entrenar e inferir un mecanismo TTT sobre un MoE de 35B en una unica Apple M4 Max de 36 GB de memoria unificada, con garantias verificadas de causalidad estricta (0.000e+00 de fuga futuro-pasado) y sin mutar el modelo base. La licencia es Apache 2.0 y el formato es exclusivamente MLX, orientado a Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador TTT-MLP Pre-LN injertado sobre backbone MoE híbrido Gated DeltaNet + QSA (Qwen4-35B-A3B) |
| Parametros totales | 43,28M en el adaptador (backbone: 35B totales) |
| Parametros activos | Aproximadamente 3B en el backbone (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 512 a 32K+ tokens (evaluado hasta 16.384 tokens en benchmarks de recall) |
| Tipos de cuantizacion | Backbone en oQ4e (MLX 4-bit); adaptador en `f32` estricto |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors para MLX), tamano del repo 0.2 GB |

## Arquitectura y entrenamiento
El backbone es un modelo Qwen4-35B-A3B con arquitectura híbrida de 40 capas que combina Gated DeltaNet y QSA (atención con estado cuantico, segun la nomenclatura del autor), en formato MoE con aproximadamente 3B parametros activos. Sobre este backbone congelado se injertan diez capas TTT-MLP Pre-LN en las capas [3, 7, 11, 15, 19, 23, 27, 31, 35, 39], usando el contrato de difusion de residuos HyperConnections con `hc_count = 4`. Cada capa injertada proyecta la media del stream de residuos a (K, V, Q) y actualiza pesos rapidos de segunda capa `W2 ∈ R^{H×m×d}` y la inversa regularizada de covarianza `P ∈ R^{H×m×m}` mediante Recursive Least Squares exactos con la identidad de Woodbury. La consulta se calcula antes de la actualizacion (query-before-update), garantizando causalidad estricta.

En prefill (batch 16 o 32) se usa un kernel Metal fusionado de Cholesky + sustitucion hacia delante de 32 hilos SIMD, sin formar nunca `S^{-1}`. En decode (batch 1) se usa Sherman-Morrison amortiguado con `decode_gamma = 8.0` para evitar bucles de auto-refuerzo en generaciones RAG largas. Se aplica olvido multiescala por cabeza con `alpha_h` log-espaciado entre 0,99 y 0,99995 (ventana efectiva de ~100 a ~20.000 tokens) y estabilizacion numerica obligatoria en `f32`. El entrenamiento se realizo en una unica Apple M4 Max de 36 GB con un curriculum de 120 pasos (24 de warmup, 64 de TBPTT extendido 1K→2K→4K y 32 de pulido bilingue 60% japones / 40% ingles), con un pico de VRAM de 24.033,2 MB y una apertura final de puerta media de |tanh(alpha_gate)| = 0,0239.

## Capacidades
- Generacion de texto autoregresiva bilingue (ingles y japones) sobre el backbone Qwen4-35B-A3B.
- Mejora de perplejidad en contexto largo mediante memoria asociativa TTT de coste O(1).
- Recall de claves densas en contexto largo: 100% (3/3) en MKAR de 48 claves con 16.384 tokens y 100% (3/3) en sobreescritura dinamica de claves a 16K.
- RAG bilingue de busqueda web en japones con contexto de ~9,5K tokens (segun el stress test reportado).
- Memoria de pesos rapidos independiente de la longitud de contexto (7,50 MiB constantes).
- No modifica el backbone: el adaptador es no destructivo y compatible con el modelo base original.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada (heredado del backbone, no documentado en el adaptador).
- Vision y audio: no disponible.

## Casos de uso
- RAG bilingue ingles-japones en produccion: el adaptador mejora la perplejidad entre un 8,4% y un 16,6% en ingles y entre un 2,4% y un 15,5% en japones sobre el backbone congelado, lo que se traduce en respuestas mas coherentes en recuperacion aumentada con ventanas de 512 a 8.192 tokens.
- Recall de claves en documentos largos: con 100% de acierto en MKAR de 48 claves a 16.384 tokens, es adecuado para tareas de extraccion de campos especificos en contratos o informes extensos donde el modelo debe localizar un dato concreto entre miles de tokens.
- Atencion al cliente automatizada en japones e ingles: el estado TTT de 7,50 MiB permite mantener memoria de conversacion multi-turno larga con coste de memoria constante, sin crecimiento del estado con la longitud del dialogo.
- Procesamiento de documentacion tecnica japonesa: el pulido bilingue 60/40 del entrenamiento y la mejora de perplejidad en Wikipedia japonesa (hasta -15,5% en win512) lo hacen util para resumir y responder preguntas sobre manuales y normativa en japones.
- Despliegue en estaciones de trabajo Apple Silicon: al entrenar e inferir en una unica M4 Max de 36 GB, permite prototipar y servir el modelo en hardware de escritorio sin GPU dedicada, con pico de VRAM de 22,1 GB en pruebas de 16K tokens.
- Investigacion en Test-Time Training: sirve como referencia reproducible de TTT-MLP con actualizaciones Woodbury/Sherman-Morrison y kernel Metal fusionado, util para experimentar con olvido multiescala y amortiguacion en decode.
- Evaluacion de mecanismos de memoria asociativa: el adaptador permite comparar ablaciones (base congelado vs sin actualizacion TTT vs TTT injertado) sobre el mismo backbone sin reentrenar, facilitando estudios controlados de memoria en contexto largo.

## Benchmarks y rendimiento
Perplejidad en WikiText-2 ingles (`test`, 8.192 tokens, ablacion de 3 vias):

| Ventana | Base congelado | Ablacion sin TTT | TTT-MLP injertado | Ganancia vs base |
|---|---:|---:|---:|---:|
| win512 | 9,921 (2,2947) | 8,551 (2,1460) | 8,275 (2,1133) | -16,6% |
| win2048 | 7,480 (2,0122) | 6,964 (1,9407) | 6,759 (1,9108) | -9,6% |
| win4096 | 7,195 (1,9733) | 6,698 (1,9018) | 6,494 (1,8709) | -9,7% |
| win8192 | 6,899 (1,9314) | 6,524 (1,8755) | 6,318 (1,8433) | -8,4% |

Perplejidad en Wikipedia japonesa (`test`, 4.096 tokens, 24 articulos disjuntos):

| Ventana | Base congelado | TTT-MLP injertado | Ganancia vs base |
|---|---:|---:|---:|
| win512 | 19,241 (2,9570) | 16,250 (2,7881) | -15,5% |
| win2048 | 13,559 (2,6071) | 12,544 (2,5292) | -7,5% |
| win4096 | 11,723 (2,4615) | 11,438 (2,4370) | -2,4% |

Recall en contexto largo y stress test RAG japones:

| Benchmark | Contexto | Resultado | VRAM pico Metal |
|---|---:|---|---:|
| EN Dense 48-Key MKAR | 16.384 tokens | 100% (3/3) | 22,1 GB |
| EN Dynamic Key-Overwrite (16k x 3) | 16.384 tokens | 100% (3/3) | no disponible (truncado en la model card) |

## Requisitos de hardware
- Inferencia del backbone completo en oQ4e: pico de VRAM Metal reportado de 22,1 GB durante el benchmark de 16.384 tokens.
- Entrenamiento del adaptador: pico de 24.033,2 MB en una Apple M4 Max de 36 GB de memoria unificada, dentro del limite cableado de 30.720 MB.
- GPU recomendadas: Apple Silicon exclusivamente (M4 Max de 36 GB o superior); no hay soporte documentado para CUDA, ROCm ni otras GPU.
- Cabe en consumer GPU: si, en Apple Silicon de gama alta con al menos 32 GB de memoria unificada; no se documenta soporte en GPU de consumo NVIDIA.
- Opciones de despliegue: MLX (`mlx`, `mlxcel`), con kernel Metal personalizado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TT0518/Qwen4-35B-A3B-woodbury-ttt-graft | 35B totales (3B activos) + 43,28M adaptador | 512 a 32K+ | Apache 2.0 | MLX | TTT-MLP injertado, solo Apple Silicon |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp (base) | 35B totales (3B activos) | no disponible | Apache 2.0 | MLX | Sin TTT; perplejidad WikiText-2 win8192 de 6,899 |
| Qwen4-35B-A3B (original) | 35B totales (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar ni adaptador |
| Alternativas TTT comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros adaptadores TTT sobre Qwen4 |

## Limitaciones y advertencias
- El adaptador solo funciona con el backbone exacto `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`; no es portable a otras cuantizaciones ni al modelo Qwen4 original sin reentrenamiento.
- Dependencia total de Apple Silicon y MLX: no hay soporte para CUDA, ROCm ni despliegue en GPU NVIDIA/AMD, lo que limita su uso en infraestructura de servidores convencional.
- Idiomas limitados a ingles y japones; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al del backbone sin adaptar.
- Riesgo de alucinacion inherente al backbone Qwen4-35B-A3B; el adaptador no elimina este comportamiento, solo mejora la perplejidad y el recall.
- La amortiguacion `decode_gamma = 8.0` en decode mitiga bucles de auto-refuerzo, pero no los elimina por completo en generaciones muy largas.
- Sesgos conocidos: no disponible en la informacion proporcionada; se heredan los del backbone y los del corpus de entrenamiento (60% japones / 40% ingles).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado por si tuviera terminos adicionales.
- El tamano del repo (0,2 GB) sugiere que solo se distribuye el adaptador, no el backbone completo; es necesario descargar el modelo base por separado.
- Los resultados de benchmarks se limitan a perplejidad y recall; no hay datos publicados de MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/TT0518/Qwen4-35B-A3B-woodbury-ttt-graft
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio MLX: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
