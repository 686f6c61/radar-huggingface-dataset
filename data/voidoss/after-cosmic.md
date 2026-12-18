# VoidOSS/After-Cosmic

## Resumen

After-Cosmic es un repositorio de VoidOSS (Talmeez Ahmad) que documenta el cierre oficial del proyecto Cosmic y la presentación de su arquitectura sucesora, Universe-LM v4 (nombre interno BTT). No es un checkpoint entrenado y listo para usar, sino un anuncio técnico que describe un stack de arquitectura personalizada orientado a entrenar e inferir modelos de lenguaje íntegramente residentes en una GPU de 8 GB (RTX 4060 Ti), sin offloading por PCIe ni sincronizaciones con CPU.

La propuesta técnica combina atención comprimida a la mitad de dimensión con RoPE completo, una ventana local de 16 tokens con mezcla 2-a-1 de KV de largo alcance, un núcleo de transformer con bucles (looped transformer) y caché KV anti-contaminación en dos bloques (Base KV y Deep KV), una cabeza de borrador auto-especulativa en el primer bucle, y un optimizador propio (BTT-Adam v2) con momento empaquetado en INT4.

Su relevancia actual es de investigación: demuestra que es posible entrenar modelos con 2,23B parámetros únicos y 6,64B efectivos dentro de 7,9 GB de VRAM, frente a los 427,9M parámetros únicos que alcanza un transformer estándar con AdamW en el mismo presupuesto. No obstante, el repositorio no publica pesos, tokenizador ni pipeline de inferencia, por lo que no es desplegable tal cual.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con atención comprimida (d_attn = d_model // 2), ventana local de 16 tokens y KV en dos bloques (Base KV + Deep KV) |
| Parametros totales | No disponible como modelo único; los experimentos reportan 9,57M únicos / 28,21M efectivos (escala de benchmark) y hasta 2,23B únicos / 6,64B efectivos (techo de entrenamiento en 8 GB) |
| Parametros activos | No disponible (no es MoE; el ahorro viene del bucle de capas y la compresión de atención) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks usan T = 512 en entrenamiento y T = 1024 para medir KV Cache |
| Tipos de cuantizacion | Pesos INT8 por fila (Int8Linear, 1 B/parámetro) dequantizados al vuelo en Tensor Cores BF16; momento del optimizador en INT4 empaquetado; entrenamiento en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no publica checkpoints; el stack es PyTorch) |

## Arquitectura y entrenamiento

Universe-LM v4 se construye sobre un transformer con núcleo en bucle: L_unique capas se ejecutan K veces (3× o más de profundidad efectiva) sin aumentar la VRAM de pesos únicos. La atención usa dimensión comprimida a la mitad (d_attn = d_model // 2) con posiciones RoPE completas, lo que reduce a la mitad los pesos Q/K/V/O, el cómputo de atención, las activaciones y el ancho del KV, reinvirtiendo los parámetros ahorrados en MLPs SwiGLU más anchos. La ventana local mantiene los últimos 16 tokens sin mezclar para sintaxis y ortografía, mientras que los pares antiguos se fusionan 2-a-1 mediante un pair-blender con puerta aprendida.

La caché KV se divide en dos bloques: Base KV se escribe una sola vez en el bucle 0 y queda estrictamente de solo lectura (paridad train-vs-decode verificada de 2,38e-07, sin contaminación), mientras que Deep KV se refina en los bucles 1..K-1 y se mezcla con Base KV mediante una puerta aprendida; el resultado es 1,97× menor que un KV estándar de la misma capa y 7,88× menor que uno de 16 capas a igual profundidad. Además, incorpora una cabeza de borrador auto-especulativa en el bucle 1 con pérdida auxiliar (96,5 tok/s en v2.1 fast-decode, +21,4% frente a un transformer estándar de 18 capas a 79,5 tok/s) sin un segundo modelo en VRAM, cross-entropy del LM-head en chunks de 128 tokens para evitar picos de logits, y el optimizador BTT-Adam v2 con segundo momento factorizado fila/columna, momento INT4 empaquetado (~0,52 B/parámetro), redondeo estocástico BF16/INT8 sin pesos maestros FP32 y actualizaciones cautelosas (m * g > 0), con un estado 15,3× menor que AdamW FP32 estándar.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor indica que el siguiente paso es entrenar checkpoints reales de Universe-LM v4+ con destilación de razonamiento al estilo DeepSeek-R1, código Python y tool calling directo.

## Capacidades

- Generación de texto autoregresiva mediante transformer con bucle y decodificación especulativa integrada (cabeza de borrador en el bucle 1).
- Razonamiento multi-paso implícito por la profundidad efectiva del bucle (K ejecuciones de L_unique capas).
- Atención de largo alcance mediante el bloque Deep KV con mezcla 2-a-1 de pares antiguos.
- Preservación de sintaxis y ortografía a corto plazo gracias a la ventana local de 16 tokens sin mezclar.
- Entrenamiento e inferencia 100% residentes en GPU de 8 GB sin offloading PCIe.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en el repositorio; el autor las anuncia como objetivo de futuros checkpoints v4+.

## Casos de uso

- Investigación en arquitecturas eficientes: el stack permite reproducir en una RTX 4060 Ti de 8 GB experimentos de escalado de profundidad efectiva (hasta 6,64B parámetros efectivos) sin clúster, útil para validar hipótesis sobre bucle de capas y compresión de atención antes de pasar a modelos mayores.
- Desarrollo de optimizadores de bajo consumo de memoria: BTT-Adam v2 con momento INT4 y sin pesos maestros FP32 reduce el estado del optimizador 15,3× frente a AdamW FP32, aplicable a cualquier proyecto que entrene transformers en GPUs consumer.
- Prototipado de decodificación especulativa sin segundo modelo: la cabeza de borrador en el bucle 1 ofrece +21,4% de velocidad frente a un transformer estándar de profundidad equivalente, útil en entornos con VRAM muy limitada donde no cabe un modelo draft separado.
- Estudio de cachés KV comprimidas: el esquema de dos bloques (Base KV de solo lectura + Deep KV refinado) con paridad train-vs-decode de 2,38e-07 sirve como referencia para implementar atención de largo contexto con memoria reducida (1,97× menor que un KV estándar de la misma capa).
- Formación académica y benchmarking de kernels: el repositorio detalla mediciones reproducibles (paso de entrenamiento, VRAM pico, pérdida de validación) que pueden servir de base para comparar implementaciones propias de atención comprimida o cuantización INT8 por fila.
- Base para futuros checkpoints de código y razonamiento: el autor anuncia entrenamiento de Universe-LM v4+ con destilación de razonamiento y tool calling, por lo que este repositorio actúa como referencia arquitectónica para quienes quieran integrar esos checkpoints cuando se publiquen.

## Benchmarks y rendimiento

Comparativa publicada por el autor frente a un transformer estándar con AdamW estándar (400 pasos, T = 512, RTX 4060 Ti de 8 GB):

| Stack | Params únicos / efectivos | Val Loss | Val PPL | VRAM pico de entrenamiento | VRAM pesos + optimizador | KV Cache (T=1024) |
|---|---|---:|---:|---:|---:|---:|
| Stock Transformer + Stock AdamW | 9,84M / 9,84M | 1,6424 | 5,17 | 687,3 MB | 112,5 MB (37,5 + 75,0) | 4.608 KB |
| Universe-LM v4 (BF16, 2-Chunk KV) + BTT-Adam v2 (INT4 m) | 9,57M / 28,21M | 1,5426 | 4,68 | 680,7 MB | 23,2 MB (18,3 + 4,9), 4,85× menor | 2.340 KB (1,97× menor) |
| Universe-LM v4 (INT8 Weights, 2-Chunk KV) + BTT-Adam v2 (INT4 m) | 9,57M / 28,21M | 1,5508 | 4,72 | 670,7 MB | 14,3 MB (9,4 + 4,9), 7,87× menor | 2.340 KB (1,97× menor) |

Techo de entrenamiento 100% residente en 8 GB (sin offloading PCIe):

| Stack | Params únicos / efectivos | VRAM pesos | VRAM optimizador | VRAM pico de entrenamiento |
|---|---|---:|---:|---:|
| Stock Transformer + Stock AdamW | 427,9M / 427,9M | 1.632 MB | 3.264 MB | 8.185 MB (límite) |
| Universe-LM v4 (BF16 + INT4 m) | 1,17B / 3,46B | 2.225 MB | 578 MB | 5.840 MB |
| Universe-LM v4 (INT8 + INT4 m) | 1,84B / 5,48B | 1.787 MB | 912 MB | 6.583 MB |
| Universe-LM v4 (INT8 + INT4 m) | 2,23B / 6,64B | 2.155 MB | 1.103 MB | 7.905 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores corresponden a métricas de entrenamiento (pérdida de validación, perplejidad, uso de VRAM) y a velocidad de decodificación (96,5 tok/s en v2.1 fast-decode frente a 79,5 tok/s de un transformer estándar de 18 capas).

## Requisitos de hardware

- VRAM de inferencia: no disponible como cifra de modelo final; los experimentos de entrenamiento reportan entre 670,7 MB y 7.905 MB de pico según escala y precisión.
- GPU objetivo declarada: RTX 4060 Ti de 8 GB, con el stack diseñado para residir al 100% en VRAM sin offloading PCIe.
- Cabe en GPU consumer: sí, el diseño está orientado a 8 GB; no se especifican requisitos para GPUs de datacenter (A100, H100) ni para RTX 4090.
- Opciones de despliegue: no disponibles (no se publican pesos ni integraciones con vLLM, llama.cpp, Ollama o TGI; el stack es PyTorch con pesos INT8/BF16 y kernels propios).
- Latencia y throughput: 96,5 tok/s en decodificación rápida v2.1 sobre RTX 4060 Ti de 8 GB, +21,4% frente a un transformer estándar de 18 capas (79,5 tok/s).

## Comparativa con modelos similares

No hay checkpoints publicados de After-Cosmic ni de Universe-LM, por lo que la comparativa se limita a las referencias internas del propio autor frente a un transformer estándar con AdamW estándar:

| Aspecto | Universe-LM v4 | Stock Transformer + AdamW |
|---|---|---|
| Parámetros únicos (techo 8 GB) | 2,23B | 427,9M |
| Parámetros efectivos (techo 8 GB) | 6,64B | 427,9M |
| VRAM de pesos + optimizador (escala 9,57M) | 14,3 MB (INT8 + INT4) | 112,5 MB |
| KV Cache a T=1024 (escala 9,57M) | 2.340 KB | 4.608 KB |
| Val Loss (400 pasos, T=512) | 1,5426 (BF16) / 1,5508 (INT8) | 1,6424 |
| Velocidad de decodificación | 96,5 tok/s (v2.1 fast-decode) | 79,5 tok/s (18 capas) |
| Licencia | MIT | No aplica (referencia) |

No se dispone de comparación con modelos open source de la misma categoría (por ejemplo, transformers pequeños con atención estándar) porque el repositorio no publica pesos ni resultados de evaluación estándar.

## Limitaciones y advertencias

- El repositorio no contiene checkpoints entrenados, tokenizador ni pipeline de inferencia; es un anuncio arquitectónico y no un modelo desplegable.
- El proyecto Cosmic, predecesor de esta arquitectura, está oficialmente cerrado y archivado; todos sus repos permanecen públicos pero sin desarrollo.
- El autor reconoce que descartar la atención real token a token limita la vinculación de contexto y el recuerdo de detalles sin trucos de tablas de búsqueda, y que el movimiento de expertos MoE por PCIe degradaba el throughput en Cosmic.
- Los benchmarks publicados son de entrenamiento a pequeña escala (400 pasos, T = 512) y no evalúan capacidades lingüísticas, de razonamiento o de código; no hay datos de MMLU, HumanEval ni GSM8K.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La cuantización INT8 por fila y el momento INT4 del optimizador son técnicas propias del autor; su reproducibilidad fuera del stack descrito no está verificada de forma independiente.
- La licencia MIT permite uso comercial, pero al no existir pesos publicados no hay modelo que desplegar bajo esa licencia.
- Las cifras de VRAM y velocidad provienen de una única GPU (RTX 4060 Ti de 8 GB) y no se han validado en otras arquitecturas de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/After-Cosmic
- Perfil del autor en Hugging Face: https://huggingface.co/VoidOSS
