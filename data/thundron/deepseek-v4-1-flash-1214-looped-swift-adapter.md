# thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter

## Resumen

`thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter` es un adaptador LoRA de profundidad recurrente publicado por el usuario `thundron` para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El adaptador introduce un bucle de capas (`L24–35`) con estado compartido entre iteraciones (`WorkspaceEntry`, rango 128) y una "coda" adicional (`L36–37`), manteniendo estrictamente congeladas las capas de lectura `L38–39` para no romper la decodificación especulativa `DSpark` de 5 tokens del modelo original. El objetivo declarado es mejorar la calidad de razonamiento en tareas de código y matemáticas mediante múltiples pasadas sobre el núcleo, con un coste de parámetros de aproximadamente 31,5 millones (~63 MB en BF16).

El adaptador se distribuye en formato MLX (orientado a Apple Silicon) y aplica una mezcla de trazas concisas verificadas ("Offline Swift Concise-Trace Mix") sobre 561 filas de Codeforces, DAPO-Math y KodCode, con selección Best-of-2 de la respuesta correcta más corta y descontaminación por 13-gramas. La segunda fase del proyecto (Milestone 1.5) añade un mecanismo de disparo adaptativo (`phase_latch`) que decide cuándo escalar de `T=1` a `T=2/3` pasadas usando señales de entropía de logits y divergencia entre flujos, sin coste FLOP adicional en la ruta `T=1`.

Es relevante porque documenta una receta reproducible de adaptación recurrente sobre un modelo frontera, con resultados de validación emparejados y significación estadística explícita, algo poco habitual en adaptadores comunitarios. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre el modelo base en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de profundidad recurrente sobre transformer MoE (modelo base `DeepSeek-V4.1-Flash-1214`); bucle en capas `L24–35`, coda en `L36–37`, capas `L38–39` congeladas |
| Parametros totales | ~31,5 M (adaptador); parámetros del modelo base: no disponible |
| Parametros activos | no disponible (el modelo base es MoE con 384 expertos enrutados MXFP4 congelados, pero no se indica el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (~63 MB), FP32 (~120 MiB); expertos enrutados del base en MXFP4 (congelados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (librería `mlx`); tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se estructura en tres bloques: un núcleo recurrente (`core/`) que aplica LoRA de rango 16 sobre atención y expertos compartidos en las capas `L24–35`, con un estado `WorkspaceEntry` de rango de entrada 128 y `b_init_scale=12.0` compartido entre iteraciones; una coda (`coda/`) con LoRA de rango 16 en `L36–37`; y las capas `L38–39` estrictamente congeladas para preservar la salida bit-exacta en `T=1` y la compatibilidad con el drafter `DSpark`. Los 384 expertos enrutados MXFP4 del modelo base permanecen congelados (KLD = 0,000 respecto al base oficial).

El entrenamiento combina varias objectives: Dual Progressive Margin (`Pass 2 < Pass 1 < Pass 0`), Partial-Span Anchor Dropout (0,35), CoT Clause Elision (0,35 × 0,20) y un ancla KL Top-128 contra el profesor (`lam_kl=0.1`). Los datos son trazas on-policy verificadas en sandbox del propio `DeepSeek-V4.1-Flash-1214`: 561 filas que cubren Codeforces (`stdin/stdout`), DAPO-Math (`\boxed{}`), KodCode (`py_assert`), trazas de ejecución con estado y retención solo-KL, con selección Best-of-2 de la respuesta correcta más corta (14,67 % de compresión media de razonamiento en problemas multi-paso con BoN) y descontaminación por 13-gramas a nivel de token (`decontam_receipt.json`).

El Milestone 1.5 añade `phase_latch_config.json`, un disparador sin FLOP adicional que decide el salto `T=1 → T=2/3` a partir de señales libres de `T=1`: divergencia entre flujos `hc_mult=4` en `L35` y EMA de entropía de logits (`ema_alpha=0.08`, warmup `W=512`, latch duro `2048`), con umbrales calibrados (`tau_entropy_bal = 1.3389`, `tau_entropy_fast = 1.9229`, `tau_hc_div_bal = 0.6581`, `tau_s2_bal = 0.2519`). Se propone además una cascada de dos etapas sin etiquetas: servir en `T=1` puro y escalar a `T=3 + LoopCD (ω=0.3)` solo cuando `finish_reason == "length"` en el conjunto de trampa.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante múltiples pasadas sobre el núcleo (`T=2`, `T=3`).
- Razonamiento conciso: el adaptador está entrenado para comprimir cadenas de pensamiento en problemas de matemáticas y código.
- Generación y verificación de código: las trazas de entrenamiento cubren Codeforces (`stdin/stdout`) y KodCode (`py_assert`).
- Matemáticas: trazas de DAPO-Math con formato `\boxed{}`.
- Ejecución con estado: trazas de ejecución con estado incluidas en el conjunto de entrenamiento.
- Compatibilidad con decodificación especulativa `DSpark` de 5 tokens del modelo base, al mantener `L38–39` congeladas y la salida `T=1` bit-exacta.
- Escalado adaptativo de cómputo (`phase_latch`): el modelo puede decidir cuándo ejecutar más pasadas según señales de entropía y divergencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático con control de presupuesto: servir en `T=1` para consultas sencillas y escalar a `T=3` cuando el `phase_latch` detecte alta entropía o divergencia entre flujos, obteniendo la mejora de NLL documentada (`-0.0125` en validación) solo en los casos difíciles.
- Generación de código competitivo: las trazas de entrenamiento provienen de Codeforces con `stdin/stdout`, por lo que el adaptador está alineado con problemas de programación con entrada y salida estándar y verificación automática.
- Compresión de cadenas de razonamiento en producción: la selección Best-of-2 de la respuesta correcta más corta (14,67 % de compresión media) reduce tokens de salida en problemas multi-paso, lo que abarata la inferencia en pipelines de agentes.
- Cascada de dos etapas para atención al cliente técnica: servir `T=1` con `DSpark` a plena velocidad y escalar únicamente las respuestas que terminen por `finish_reason == "length"` (trampa de truncamiento) a `T=3 + LoopCD`, evitando el coste de múltiples pasadas en el caso común.
- Evaluación de investigación en profundidad recurrente: el repositorio documenta brazos de validación emparejados (`N=40`) con test de signos exacto, útil como referencia reproducible para estudiar adaptadores recurrentes sobre modelos MoE frontera.
- Integración en flujos de desarrollo sobre Apple Silicon: al distribuirse en MLX, el adaptador se puede cargar directamente en `mlx` para prototipado local de razonamiento y código sin necesidad de GPUs NVIDIA.
- Despliegue con decodificación especulativa existente: al preservar la salida `T=1` bit-exacta y las capas `L38–39` congeladas, el adaptador se puede insertar en un despliegue que ya use el drafter `DSpark` sin reentrenarlo.

## Benchmarks y rendimiento

Resultados de validación multi-brazo sobre `N = 40` filas estratificadas de validación (según la model card):

| Brazo | NLL medio de validación (↓ mejor) | Δ NLL vs Stock `T=1` | KL medio vs Stock `T=1` |
|---|---:|---:|---:|
| Stock Base (`T=1`, bit-exacto) | 0,4361 | 0,0000 | 0,0000 |
| 1-Pass Same-LoRA Control (`T=1`, `control=True`) | 0,4259 | -0,0102 | 0,0035 |
| Looped `T=2` (`ω=0.0`) | 0,4300 | -0,0062 | 0,0150 |
| Looped `T=3` (`ω=0.0`) | 0,4237 | -0,0125 | 0,0101 |
| Looped `T=3 + LoopCD (ω=0.3)` | 0,4261 | -0,0100 | 0,0128 |

Significación emparejada (test de signos exacto bilateral, `N = 40`):

| Comparación | Victorias / derrotas | p-valor exacto |
|---|---:|---:|
| `T=3` vs Stock `T=1` | 36 / 4 | 0,000000 |
| `T=3` vs 1-Pass Same-LoRA Control | 29 / 11 | 0,006427 |
| `T=3 + LoopCD (ω=0.3)` vs Stock `T=1` | 33 / 7 | 0,000042 |
| `T=3 + LoopCD (ω=0.3)` vs 1-Pass Control | 14 / 26 | 0,080690 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM del adaptador: ~63 MB en BF16 y ~120 MiB en FP32; el modelo base `DeepSeek-V4.1-Flash-1214` no tiene requisitos publicados en la información disponible.
- GPU recomendadas: no disponible para el modelo base; el adaptador está en formato MLX, orientado a Apple Silicon (M-series) con memoria unificada.
- Cabe en GPU de consumo: el adaptador por sí solo sí; el modelo base no se puede evaluar con los datos disponibles.
- Opciones de despliegue: librería `mlx` (formato nativo del repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la ruta `T=1` preserva la salida bit-exacta y la decodificación especulativa `DSpark` de 5 tokens, pero no cuantifica latencia ni tokens por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores recurrentes de profundidad sobre modelos MoE frontera) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El adaptador hereda los sesgos del modelo base `DeepSeek-V4.1-Flash-1214`, que no se documentan en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; los benchmarks publicados son de NLL y KL sobre validación, no de fidelidad factual.
- Limitaciones de contexto e idioma: no disponibles. No se indica la longitud de contexto del modelo base ni los idiomas soportados.
- Restricciones de licencia: MIT, coincidente con el modelo base. No se documentan restricciones adicionales para uso comercial.
- Validación limitada: los resultados se basan en `N = 40` filas de validación estratificadas; el tamaño muestral es pequeño y el test de signos exacto, aunque significativo en varios brazos, no sustituye a una evaluación en benchmarks estándar.
- Brazo `T=3 + LoopCD (ω=0.3)` frente al control 1-Pass: el p-valor es 0,080690, por encima del umbral convencional de 0,05; la mejora frente al control no es concluyente.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 16 de diciembre de 2026, sin historial de uso comunitario.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar `deepseek-ai/DeepSeek-V4.1-Flash-1214` y aplicar el LoRA, con el coste de memoria del base completo.
- Formato exclusivo MLX: no se distribuyen pesos en safetensors ni GGUF, lo que limita el despliegue fuera de Apple Silicon o de entornos con soporte MLX.
- Umbrales calibrados: los valores de `phase_latch` (`tau_entropy_bal`, `tau_hc_div_bal`, etc.) están calibrados para este modelo base y conjunto de validación; su transferencia a otras distribuciones de entrada no está verificada.
- Etiquetas think: el disparador `phase_latch` depende de los IDs de control del modelo base (`<think>=128821`, salida `[128822, 128825, 128806, 128840, 1]`); cambios en el tokenizador o en el modelo base invalidarían la calibración.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
